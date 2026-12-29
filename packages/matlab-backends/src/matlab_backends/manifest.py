"""Declarative YAML/JSON manifest driver for batch MATLAB-to-Python translation."""

from __future__ import annotations

import json
from dataclasses import dataclass
from fnmatch import fnmatch
from pathlib import Path
from typing import Any

import yaml

from matlab_backends._version import __version__ as _COMPILER_VERSION
from matlab_backends.class_emitter import (
    _build_imports_for_module,
    emit_class_package,
    ensure_lazy_helper,
)
from matlab_backends.numpy_visitor import NumpyBackendVisitor, _safe_ident
from matlab_ir import MatlabSymbolTable, lower_class_folder, lower_file
from matlab_runtime_numpy._version import __version__ as _RUNTIME_VERSION


@dataclass(frozen=True, slots=True)
class TranslationManifest:
    """Declarative specification of MATLAB classes, functions, and tests to translate."""

    name: str
    source_root: Path
    output_src_root: Path
    output_package: str
    output_tests_root: Path | None = None
    extends: tuple[Path, ...] = ()
    parent_manifests: tuple[TranslationManifest, ...] = ()
    classes: tuple[str, ...] = ()
    root_functions: tuple[str, ...] = ()
    exclude_patterns: tuple[str, ...] = ()
    external_symbols: tuple[tuple[str, str, str], ...] = ()  # (matlab_name, py_module, py_attr)
    test_suites: tuple[str, ...] = ()


def _resolve_extend_path(raw_entry: str, *, manifest_dir: Path, repo_root: Path) -> Path:
    candidate_repo = (repo_root / raw_entry).resolve()
    if candidate_repo.is_file():
        return candidate_repo
    candidate_rel = (manifest_dir / raw_entry).resolve()
    if candidate_rel.is_file():
        return candidate_rel
    msg = (
        f"Extended manifest {raw_entry!r} not found relative to repo root "
        f"({repo_root}) or manifest directory ({manifest_dir})"
    )
    raise FileNotFoundError(msg)


def load_manifest(
    manifest_path: Path | str,
    *,
    repo_root: Path,
    _seen: frozenset[Path] = frozenset(),
) -> TranslationManifest:
    """Load a YAML or JSON translation manifest resolved against *repo_root*."""
    path = Path(manifest_path).resolve()
    if path in _seen:
        msg = f"Circular manifest extends detected involving {path}"
        raise ValueError(msg)
    next_seen = _seen | {path}

    text = path.read_text(encoding="utf-8")
    raw: dict[str, Any] = (
        json.loads(text) if path.suffix.lower() == ".json" else yaml.safe_load(text)
    )
    ext_syms: list[tuple[str, str, str]] = []
    for k, spec in (raw.get("external_symbols") or {}).items():
        ext_syms.append((str(k), str(spec["module"]), str(spec["attr"])))

    raw_extends = raw.get("extends") or ()
    if isinstance(raw_extends, (str, Path)):
        raw_extends = [str(raw_extends)]
    resolved_extends: list[Path] = []
    parents: list[TranslationManifest] = []
    for ext_entry in raw_extends:
        ext_path = _resolve_extend_path(
            str(ext_entry), manifest_dir=path.parent, repo_root=repo_root
        )
        resolved_extends.append(ext_path)
        parents.append(load_manifest(ext_path, repo_root=repo_root, _seen=next_seen))

    out_tests = raw.get("output_tests_root")
    return TranslationManifest(
        name=str(raw.get("name", path.stem)),
        source_root=(repo_root / raw["source_root"]).resolve(),
        output_src_root=(repo_root / raw["output_src_root"]).resolve(),
        output_package=str(raw["output_package"]),
        output_tests_root=(repo_root / out_tests).resolve() if out_tests else None,
        extends=tuple(resolved_extends),
        parent_manifests=tuple(parents),
        classes=tuple(str(c) for c in (raw.get("classes") or ())),
        root_functions=tuple(str(f) for f in (raw.get("root_functions") or ())),
        exclude_patterns=tuple(str(p) for p in (raw.get("exclude_patterns") or ())),
        external_symbols=tuple(ext_syms),
        test_suites=tuple(str(s) for s in (raw.get("test_suites") or ())),
    )


@dataclass(frozen=True, slots=True)
class ManifestReport:
    classes_translated: int
    root_functions_translated: int
    tests_translated: int
    files_written: int


def _build_symbol_registry(
    manifest: TranslationManifest,
) -> tuple[dict[str, tuple[str, str]], dict[str, tuple[str, str]]]:
    """Build ``(symbol_registry, base_class_imports)`` for *manifest* and its ``extends`` chain."""
    sym_reg: dict[str, tuple[str, str]] = {}
    base_imports: dict[str, tuple[str, str]] = {}

    # Seed from parent manifests first so child manifests can reference parent packages cleanly
    for parent in manifest.parent_manifests:
        p_sym, p_base = _build_symbol_registry(parent)
        sym_reg.update(p_sym)
        base_imports.update(p_base)

    pkg = manifest.output_package
    for cls_name in manifest.classes:
        safe_cls = _safe_ident(cls_name)
        mod_path = f"{pkg}.{safe_cls}._class"
        sym_reg[cls_name] = (mod_path, safe_cls)
        base_imports[cls_name] = (mod_path, safe_cls)

    for fn_rel in manifest.root_functions:
        stem = Path(fn_rel).stem
        safe_fn = _safe_ident(stem)
        sym_reg[stem] = (f"{pkg}.{safe_fn}", safe_fn)

    for m_name, py_mod, py_attr in manifest.external_symbols:
        sym_reg[m_name] = (py_mod, py_attr)
        base_imports.setdefault(m_name, (py_mod, py_attr))

    return sym_reg, base_imports


def _collect_inherited_symbol_sets(
    manifest: TranslationManifest,
) -> tuple[frozenset[str], frozenset[str]]:
    """Collect ``(class_names, external_func_names)`` across *manifest* and its parents."""
    cls_set: set[str] = set()
    fn_set: set[str] = set()
    for parent in manifest.parent_manifests:
        p_cls, p_fn = _collect_inherited_symbol_sets(parent)
        cls_set.update(p_cls)
        fn_set.update(p_fn)
    cls_set.update(manifest.classes)
    cls_set.update(m_name for m_name, _, _ in manifest.external_symbols)
    fn_set.update(Path(fn_rel).stem for fn_rel in manifest.root_functions)
    return frozenset(cls_set), frozenset(fn_set)


def run_manifest(
    manifest: TranslationManifest,
    *,
    translate_tests: bool = True,
    verbose: bool = False,
) -> ManifestReport:
    """Execute a :class:`TranslationManifest` end-to-end."""
    table = MatlabSymbolTable.from_directories([manifest.source_root])
    sym_reg, base_imports = _build_symbol_registry(manifest)
    class_names, external_func_names = _collect_inherited_symbol_sets(manifest)
    class_method_names = table._all_class_methods

    out_root = manifest.output_src_root
    out_root.mkdir(parents=True, exist_ok=True)
    ensure_lazy_helper(out_root)

    files_written = 1  # _lazy.py

    # 1. Translate all @ClassName/ folders in declared topological order
    for cls_name in manifest.classes:
        cls_dir = manifest.source_root / f"@{cls_name}"
        bundle = lower_class_folder(
            cls_dir,
            symbol_table=table,
            exclude_patterns=manifest.exclude_patterns,
        )
        cls_out = out_root / _safe_ident(cls_name)
        written = emit_class_package(
            bundle,
            cls_out,
            package_root=manifest.output_package,
            symbol_registry=sym_reg,
            base_class_imports=base_imports,
            class_names=class_names,
            class_method_names=class_method_names,
            external_func_names=external_func_names,
        )
        files_written += len(written)
        if verbose:
            print(
                f"  Class @{cls_name}: {len(bundle.method_modules)} methods, "
                f"{len(bundle.private_modules)} privates -> {cls_out}"
            )

    # 2. Translate root standalone functions
    for fn_rel in manifest.root_functions:
        src_path = manifest.source_root / fn_rel
        mod = lower_file(src_path, symbol_table=table)
        extra_imps, _ = _build_imports_for_module(
            mod,
            package_root=manifest.output_package,
            symbol_registry=sym_reg,
        )
        code = NumpyBackendVisitor(
            extra_imports=extra_imps,
            class_names=class_names,
            class_method_names=class_method_names,
            external_func_names=external_func_names,
        ).emit(mod)
        dst_path = out_root / f"{_safe_ident(src_path.stem)}.py"
        dst_path.write_text(code, encoding="utf-8")
        files_written += 1
        if verbose:
            print(f"  Root {fn_rel} -> {dst_path}")

    # Ensure translated/__init__.py binds installed classes cleanly and stamps version provenance
    pkg_init = out_root / "__init__.py"
    safe_classes = tuple(_safe_ident(c) for c in manifest.classes)
    init_lines = [
        f'"""Auto-translated Chebfun packages from manifest {manifest.name!r}."""',
        "",
        "from __future__ import annotations",
        "",
        "import importlib",
        "from pathlib import Path",
        "from typing import Any",
        "",
        f"__manifest_name__: str = {manifest.name!r}",
        f"__compiler_version__: str = {_COMPILER_VERSION!r}",
        f"__runtime_version__: str = {_RUNTIME_VERSION!r}",
        "",
        "_PKG_DIR: Path = Path(__file__).resolve().parent",
        "",
        f"_CLASSES: tuple[str, ...] = {safe_classes!r}",
        "",
        "",
        "def refresh_exports() -> None:",
        '    """Bind all translated MATLAB classes currently installed on disk."""',
        "    for cls_name in _CLASSES:",
        "        if (_PKG_DIR / cls_name).is_dir():",
        '            mod = importlib.import_module(f"{__name__}.{cls_name}")',
        "            globals()[cls_name] = getattr(mod, cls_name)",
        "",
        "",
        "def __getattr__(name: str) -> Any:",
        "    if name in _CLASSES and (_PKG_DIR / name).is_dir():",
        '        mod = importlib.import_module(f"{__name__}.{name}")',
        "        val = getattr(mod, name)",
        "        globals()[name] = val",
        "        return val",
        '    msg = f"module {__name__!r} has no attribute {name!r}"',
        "    raise AttributeError(msg)",
        "",
        "",
        "refresh_exports()",
        "",
    ]
    pkg_init.write_text("\n".join(init_lines), encoding="utf-8")
    files_written += 1

    # 3. Translate test suites if requested
    tests_translated = 0
    if translate_tests and manifest.output_tests_root is not None:
        manifest.output_tests_root.mkdir(parents=True, exist_ok=True)
        root_test_init = manifest.output_tests_root / "__init__.py"
        if not root_test_init.exists():
            root_test_init.write_text('"""Auto-translated Chebfun tests."""\n', encoding="utf-8")

        for suite_rel in manifest.test_suites:
            suite_dir = manifest.source_root / suite_rel
            suite_name = suite_dir.name
            dst_suite_dir = manifest.output_tests_root / suite_name
            dst_suite_dir.mkdir(parents=True, exist_ok=True)
            (dst_suite_dir / "__init__.py").write_text(
                f'"""Auto-translated tests for {suite_name}."""\n', encoding="utf-8"
            )
            for m_file in sorted(suite_dir.glob("test_*.m")):
                if any(fnmatch(m_file.stem, pat) for pat in manifest.exclude_patterns):
                    continue
                mod = lower_file(m_file, symbol_table=table)
                extra_imps, _ = _build_imports_for_module(
                    mod,
                    package_root=manifest.output_package,
                    symbol_registry=sym_reg,
                )
                code = NumpyBackendVisitor(
            extra_imports=extra_imps,
            class_names=class_names,
            class_method_names=class_method_names,
            external_func_names=external_func_names,
        ).emit(mod)
                dst_path = dst_suite_dir / f"{_safe_ident(m_file.stem)}.py"
                dst_path.write_text(code, encoding="utf-8")
                tests_translated += 1
                files_written += 1

        # Keep backward-compatible Phase 4 root test files updated for 1D chebtech2 manifests
        if "tests/chebtech2" in manifest.test_suites:
            for compat_name in ("test_chebpts", "test_vals2coeffs", "test_alias"):
                src_compat = manifest.source_root / "tests" / "chebtech2" / f"{compat_name}.m"
                if src_compat.is_file():
                    mod = lower_file(src_compat, symbol_table=table)
                    extra_imps, _ = _build_imports_for_module(
                        mod,
                        package_root=manifest.output_package,
                        symbol_registry=sym_reg,
                    )
                    code = NumpyBackendVisitor(
                        extra_imports=extra_imps,
                        class_names=class_names,
                        class_method_names=class_method_names,
                        external_func_names=external_func_names,
                    ).emit(mod)
                    (manifest.output_tests_root / f"{compat_name}.py").write_text(
                        code, encoding="utf-8"
                    )
                    files_written += 1

    return ManifestReport(
        classes_translated=len(manifest.classes),
        root_functions_translated=len(manifest.root_functions),
        tests_translated=tests_translated,
        files_written=files_written,
    )
