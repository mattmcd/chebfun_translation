"""End-to-end MATLAB lowering pipeline: ANTLR4 Parse Tree -> Raw IR -> Resolved & Tagged IR."""

from __future__ import annotations

from collections.abc import Collection
from fnmatch import fnmatch
from pathlib import Path

from matlab_antlr import parse_file, parse_source
from matlab_ir.lowering import lower_parse_tree
from matlab_ir.nodes import ClassBundle, Identifier, MethodBlock, Module, NumberLiteral
from matlab_ir.resolve import resolve_symbols
from matlab_ir.semantics import tag_semantics
from matlab_ir.symbol_table import MatlabSymbolTable


class MatlabSyntaxError(ValueError):
    """Raised when ``matlab-antlr`` reports syntax errors during IR lowering."""


def _block_has_true_attr(block: MethodBlock, attr_name: str) -> bool:
    for a in block.attributes:
        if a.name != attr_name:
            continue
        if a.negated:
            return False
        if a.value is None:
            return True
        if isinstance(a.value, Identifier) and a.value.name.lower() == "true":
            return True
        if isinstance(a.value, NumberLiteral) and a.value.raw == "1":
            return True
        return False
    return False


def _matches_any(name: str, patterns: Collection[str]) -> bool:
    return any(fnmatch(name, pat) for pat in patterns)


def lower_source(
    source: str,
    *,
    module_name: str = "<anonymous>",
    source_path: Path | str | None = None,
    symbol_table: MatlabSymbolTable | None = None,
    resolve: bool = True,
    tag: bool = True,
    is_handle_class: bool = False,
) -> Module:
    """Parse MATLAB source text and lower it through the full ``matlab-ir`` pipeline."""
    parsed = parse_source(source, source_path=Path(source_path) if source_path else None)
    if not parsed.ok:
        raise MatlabSyntaxError(parsed.format_errors())

    module = lower_parse_tree(parsed.tree, module_name=module_name, source_path=source_path)
    if resolve:
        module = resolve_symbols(module, symbol_table=symbol_table)
    if tag:
        module = tag_semantics(module, is_handle_class=is_handle_class)
    return module


def lower_file(
    path: Path | str,
    *,
    symbol_table: MatlabSymbolTable | None = None,
    resolve: bool = True,
    tag: bool = True,
    is_handle_class: bool = False,
) -> Module:
    """Parse a MATLAB ``.m`` file from disk and lower it into a normalized ``Module`` IR."""
    file_path = Path(path)
    parsed = parse_file(file_path)
    if not parsed.ok:
        raise MatlabSyntaxError(parsed.format_errors())

    module = lower_parse_tree(parsed.tree, module_name=file_path.stem, source_path=file_path)
    if resolve:
        module = resolve_symbols(module, symbol_table=symbol_table)
    if tag:
        module = tag_semantics(module, is_handle_class=is_handle_class)
    return module


def lower_class_folder(
    class_dir: Path | str,
    *,
    symbol_table: MatlabSymbolTable | None = None,
    exclude_patterns: Collection[str] = (),
    package: str | None = None,
) -> ClassBundle:
    """Lower an entire MATLAB ``@ClassName/`` folder into a ``ClassBundle`` IR.

    Merges ``@ClassName/ClassName.m`` (if present), standalone ``@ClassName/*.m``
    method files, and ``@ClassName/private/*.m`` helpers, inheriting static and
    handle-class metadata from *symbol_table*.
    """
    folder = Path(class_dir).resolve()
    if not folder.is_dir():
        msg = f"MATLAB class directory not found: {folder}"
        raise FileNotFoundError(msg)

    cls_name = folder.name[1:] if folder.name.startswith("@") else folder.name
    table = (
        symbol_table
        if symbol_table is not None
        else MatlabSymbolTable.from_directories([folder.parent])
    )
    is_handle = table.is_handle_class(cls_name)

    classdef_path = folder / f"{cls_name}.m"
    classdef_mod: Module | None = None
    superclasses: tuple[str, ...] = ()
    local_static: set[str] = set()
    abstract_methods: set[str] = set()

    if classdef_path.is_file():
        classdef_mod = lower_file(
            classdef_path,
            symbol_table=table,
            is_handle_class=is_handle,
        )
        if classdef_mod.classes:
            cls_def = classdef_mod.classes[0]
            superclasses = cls_def.superclasses
            if "handle" in superclasses:
                is_handle = True
            for mb in cls_def.method_blocks:
                is_static = _block_has_true_attr(mb, "Static")
                is_abstract = _block_has_true_attr(mb, "Abstract")
                for fn in mb.functions:
                    if is_static:
                        local_static.add(fn.name)
                    if is_abstract:
                        abstract_methods.add(fn.name)
                for sig in mb.signatures:
                    if is_static:
                        local_static.add(sig.name)
                    if is_abstract:
                        abstract_methods.add(sig.name)

    method_modules: list[tuple[str, Module]] = []
    for m_file in sorted(folder.glob("*.m")):
        stem = m_file.stem
        if stem == cls_name:
            continue
        if _matches_any(stem, exclude_patterns):
            continue
        mod = lower_file(m_file, symbol_table=table, is_handle_class=is_handle)
        method_modules.append((stem, mod))
        if table.is_static_method(cls_name, stem):
            local_static.add(stem)

    private_modules: list[tuple[str, Module]] = []
    priv_dir = folder / "private"
    if priv_dir.is_dir():
        for p_file in sorted(priv_dir.glob("*.m")):
            stem = p_file.stem
            if _matches_any(stem, exclude_patterns):
                continue
            mod = lower_file(p_file, symbol_table=table, is_handle_class=is_handle)
            private_modules.append((stem, mod))

    # Include inherited static method names for methods implemented in this folder
    for cname in (cls_name, *table.get_ancestors(cls_name)):
        info = table.classes.get(cname)
        if info is not None:
            for sm in info.static_methods:
                if sm in {m for m, _ in method_modules} or sm in local_static:
                    local_static.add(sm)

    return ClassBundle(
        name=cls_name,
        package=package,
        classdef_module=classdef_mod,
        method_modules=tuple(method_modules),
        private_modules=tuple(private_modules),
        superclasses=superclasses,
        static_methods=tuple(sorted(local_static)),
        abstract_methods=tuple(sorted(abstract_methods)),
        is_handle=is_handle,
    )
