"""Package-per-class Python/NumPy code emitter for ``matlab-ir`` ``ClassBundle`` nodes."""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from pathlib import Path

from matlab_backends.numpy_visitor import NumpyBackendVisitor, _safe_ident
from matlab_ir import (
    AmbiguousAccess,
    AnonymousFunc,
    Assign,
    BinaryOp,
    Call,
    CellLiteral,
    ClassBundle,
    ColonExpr,
    DynamicFieldAccess,
    Expr,
    ExprStmt,
    FieldAccess,
    ForLoop,
    FuncHandle,
    FunctionDef,
    Identifier,
    IfStmt,
    IndexAccess,
    MatrixLiteral,
    Module,
    SpmdStmt,
    Stmt,
    SuperclassAccess,
    SwitchStmt,
    TryStmt,
    UnaryOp,
    WhileLoop,
)

_LAZY_MODULE_SOURCE = '''"""Lazy symbol resolver preventing circular imports across classes."""

from __future__ import annotations

import importlib
from typing import Any


class LazySymbol:
    """Resolve ``module.attr`` lazily on first attribute access or call."""

    __slots__ = ("_attr", "_mod", "_resolved")

    def __init__(self, module_name: str, attr_name: str) -> None:
        self._mod = module_name
        self._attr = attr_name
        self._resolved: Any = None

    def _get(self) -> Any:
        if self._resolved is None:
            self._resolved = getattr(importlib.import_module(self._mod), self._attr)
        return self._resolved

    def __call__(self, *args: Any, **kwargs: Any) -> Any:
        return self._get()(*args, **kwargs)

    def __getattr__(self, name: str) -> Any:
        return getattr(self._get(), name)

    def __copy__(self) -> LazySymbol:
        return self

    def __deepcopy__(self, _memo: Any) -> LazySymbol:
        return self
'''


def ensure_lazy_helper(translated_root: Path) -> Path:
    """Write ``_lazy.py`` in *translated_root* if needed and return its path."""
    translated_root.mkdir(parents=True, exist_ok=True)
    path = translated_root / "_lazy.py"
    path.write_text(_LAZY_MODULE_SOURCE, encoding="utf-8")
    return path


def _collect_referenced_names(module: Module) -> set[str]:
    """Collect all identifier, call-target, and func-handle names referenced in *module*."""
    names: set[str] = set()

    def _walk_expr(expr: Expr | None) -> None:
        if expr is None:
            return
        if isinstance(expr, Identifier):
            names.add(expr.name)
        elif isinstance(expr, FuncHandle):
            names.add(expr.target)
            if "." in expr.target:
                names.add(expr.target.split(".", 1)[0])
        elif isinstance(expr, UnaryOp):
            _walk_expr(expr.operand)
        elif isinstance(expr, BinaryOp):
            _walk_expr(expr.left)
            _walk_expr(expr.right)
        elif isinstance(expr, ColonExpr):
            _walk_expr(expr.start)
            _walk_expr(expr.step)
            _walk_expr(expr.stop)
        elif isinstance(expr, (MatrixLiteral, CellLiteral)):
            for row in expr.rows:
                for item in row:
                    _walk_expr(item)
        elif isinstance(expr, AnonymousFunc):
            _walk_expr(expr.body)
        elif isinstance(expr, FieldAccess):
            _walk_expr(expr.target)
        elif isinstance(expr, DynamicFieldAccess):
            _walk_expr(expr.target)
            _walk_expr(expr.field_expr)
        elif isinstance(expr, SuperclassAccess):
            names.add(expr.superclass)
            _walk_expr(expr.target)
        elif isinstance(expr, Call):
            _walk_expr(expr.target)
            for a in expr.args:
                _walk_expr(a)
        elif isinstance(expr, IndexAccess):
            _walk_expr(expr.target)
            for i in expr.indices:
                _walk_expr(i)
        elif isinstance(expr, AmbiguousAccess):
            _walk_expr(expr.target)
            for a in expr.args:
                _walk_expr(a)

    def _walk_stmts(stmts: Sequence[Stmt]) -> None:
        for stmt in stmts:
            if isinstance(stmt, Assign):
                for t in stmt.targets:
                    _walk_expr(t)
                _walk_expr(stmt.value)
            elif isinstance(stmt, ExprStmt):
                _walk_expr(stmt.expr)
            elif isinstance(stmt, IfStmt):
                _walk_expr(stmt.condition)
                _walk_stmts(stmt.then_body)
                for br in stmt.elseif_branches:
                    _walk_expr(br.condition)
                    _walk_stmts(br.body)
                _walk_stmts(stmt.else_body)
            elif isinstance(stmt, SwitchStmt):
                _walk_expr(stmt.expr)
                for c in stmt.cases:
                    _walk_expr(c.expr)
                    _walk_stmts(c.body)
                _walk_stmts(stmt.otherwise_body)
            elif isinstance(stmt, ForLoop):
                _walk_expr(stmt.iterable)
                _walk_stmts(stmt.body)
            elif isinstance(stmt, WhileLoop):
                _walk_expr(stmt.condition)
                _walk_stmts(stmt.body)
            elif isinstance(stmt, TryStmt):
                _walk_stmts(stmt.try_body)
                _walk_stmts(stmt.catch_body)
            elif isinstance(stmt, SpmdStmt):
                _walk_stmts(stmt.body)

    def _walk_fn(fn: FunctionDef) -> None:
        _walk_stmts(fn.body)
        for nf in fn.nested_functions:
            _walk_fn(nf)

    for cls in module.classes:
        for pb in cls.property_blocks:
            for prop in pb.properties:
                _walk_expr(prop.default)
        for mb in cls.method_blocks:
            for fn in mb.functions:
                _walk_fn(fn)
    for fn in module.functions:
        _walk_fn(fn)
    _walk_stmts(module.statements)
    return names


def _build_imports_for_module(
    module: Module,
    *,
    package_root: str,
    symbol_registry: Mapping[str, tuple[str, str]],
    exclude_names: set[str] | None = None,
    private_names: Sequence[str] = (),
    private_import_prefix: str = "._private",
) -> tuple[list[str], dict[str, str]]:
    """Build lazy symbol imports for external classes/functions referenced by *module*."""
    referenced = _collect_referenced_names(module)
    excluded = set(exclude_names or ())
    excluded.update(fn.name for fn in module.functions)
    excluded.update(cls.name for cls in module.classes)

    imports: list[str] = []
    private_aliases: dict[str, str] = {}
    need_lazy = False
    lazy_lines: list[str] = []

    for sym in sorted(referenced):
        if sym in excluded or sym not in symbol_registry:
            continue
        mod_path, attr_name = symbol_registry[sym]
        need_lazy = True
        safe_sym = _safe_ident(sym)
        lazy_lines.append(f"{safe_sym} = LazySymbol({mod_path!r}, {attr_name!r})")

    if need_lazy:
        imports.append(f"from {package_root}._lazy import LazySymbol")
        imports.extend(lazy_lines)

    for pname in sorted(private_names):
        if pname in referenced and pname not in excluded:
            safe_p = _safe_ident(pname)
            alias = f"_priv_{safe_p}"
            imports.append(f"from {private_import_prefix}.{safe_p} import {safe_p} as {alias}")
            private_aliases[pname] = alias

    return imports, private_aliases


def _dunder_lines_for_methods(cls_ident: str, own_methods: set[str]) -> list[str]:
    """Generate Python operator dunder bindings on *cls_ident* for MATLAB operator methods."""
    lines: list[str] = []

    if "plus" in own_methods:
        lines.extend(
            [
                "def _dunder_add(self: Any, other: Any) -> Any:",
                f"    return {cls_ident}.plus(self, other)",
                "def _dunder_radd(self: Any, other: Any) -> Any:",
                f"    return {cls_ident}.plus(other, self)",
                f"{cls_ident}.__add__ = _dunder_add",
                f"{cls_ident}.__radd__ = _dunder_radd",
            ]
        )

    if "minus" in own_methods:
        lines.extend(
            [
                "def _dunder_sub(self: Any, other: Any) -> Any:",
                f"    return {cls_ident}.minus(self, other)",
                "def _dunder_rsub(self: Any, other: Any) -> Any:",
                f"    return {cls_ident}.minus(other, self)",
                f"{cls_ident}.__sub__ = _dunder_sub",
                f"{cls_ident}.__rsub__ = _dunder_rsub",
            ]
        )

    if "uminus" in own_methods:
        lines.append(f"{cls_ident}.__neg__ = lambda self: {cls_ident}.uminus(self)")

    if "uplus" in own_methods:
        lines.append(f"{cls_ident}.__pos__ = lambda self: {cls_ident}.uplus(self)")

    if "mtimes" in own_methods or "times" in own_methods:
        has_m = "mtimes" in own_methods
        has_t = "times" in own_methods
        if has_m and has_t:
            lines.extend(
                [
                    "def _dunder_mul(self: Any, other: Any) -> Any:",
                    f"    if isinstance(other, {cls_ident}):",
                    f"        return {cls_ident}.times(self, other)",
                    f"    return {cls_ident}.mtimes(self, other)",
                    "def _dunder_rmul(self: Any, other: Any) -> Any:",
                    f"    return {cls_ident}.mtimes(other, self)",
                    f"{cls_ident}.__mul__ = _dunder_mul",
                    f"{cls_ident}.__rmul__ = _dunder_rmul",
                    f"{cls_ident}.__matmul__ = lambda self, other: {cls_ident}.mtimes(self, other)",
                ]
            )
        elif has_m:
            lines.extend(
                [
                    f"{cls_ident}.__mul__ = lambda self, other: {cls_ident}.mtimes(self, other)",
                    f"{cls_ident}.__rmul__ = lambda self, other: {cls_ident}.mtimes(other, self)",
                    f"{cls_ident}.__matmul__ = lambda self, other: {cls_ident}.mtimes(self, other)",
                ]
            )
        else:
            lines.extend(
                [
                    f"{cls_ident}.__mul__ = lambda self, other: {cls_ident}.times(self, other)",
                    f"{cls_ident}.__rmul__ = lambda self, other: {cls_ident}.times(other, self)",
                ]
            )

    if "mrdivide" in own_methods or "rdivide" in own_methods:
        has_mr = "mrdivide" in own_methods
        has_r = "rdivide" in own_methods
        if has_mr and has_r:
            lines.extend(
                [
                    "def _dunder_truediv(self: Any, other: Any) -> Any:",
                    f"    if isinstance(other, {cls_ident}):",
                    f"        return {cls_ident}.rdivide(self, other)",
                    f"    return {cls_ident}.mrdivide(self, other)",
                    "def _dunder_rtruediv(self: Any, other: Any) -> Any:",
                    f"    return {cls_ident}.rdivide(other, self)",
                    f"{cls_ident}.__truediv__ = _dunder_truediv",
                    f"{cls_ident}.__rtruediv__ = _dunder_rtruediv",
                ]
            )
        elif has_mr:
            lines.append(
                f"{cls_ident}.__truediv__ = lambda self, other: {cls_ident}.mrdivide(self, other)"
            )
        else:
            lines.extend(
                [
                    "def _dunder_truediv(self: Any, other: Any) -> Any:",
                    f"    return {cls_ident}.rdivide(self, other)",
                    "def _dunder_rtruediv(self: Any, other: Any) -> Any:",
                    f"    return {cls_ident}.rdivide(other, self)",
                    f"{cls_ident}.__truediv__ = _dunder_truediv",
                    f"{cls_ident}.__rtruediv__ = _dunder_rtruediv",
                ]
            )

    if "mldivide" in own_methods:
        lines.append(
            f"{cls_ident}.__mldivide__ = lambda self, other: {cls_ident}.mldivide(self, other)"
        )

    if "power" in own_methods or "mpower" in own_methods:
        op_fn = "power" if "power" in own_methods else "mpower"
        lines.extend(
            [
                f"{cls_ident}.__pow__ = lambda self, other: {cls_ident}.{op_fn}(self, other)",
                f"{cls_ident}.__rpow__ = lambda self, other: {cls_ident}.{op_fn}(other, self)",
            ]
        )

    if "feval" in own_methods:
        lines.append(f"{cls_ident}.__call__ = lambda self, *args: {cls_ident}.feval(self, *args)")

    if "length" in own_methods:
        lines.append(
            f"{cls_ident}.__len__ = lambda self: int(ml.ml_scalar({cls_ident}.length(self)))"
        )

    return lines


def emit_class_package(
    bundle: ClassBundle,
    out_dir: Path,
    *,
    package_root: str,
    symbol_registry: Mapping[str, tuple[str, str]],
    base_class_imports: Mapping[str, tuple[str, str]],
    extra_symbol_aliases: Mapping[str, str] | None = None,
    class_names: frozenset[str] = frozenset(),
    class_method_names: frozenset[str] = frozenset(),
    external_func_names: frozenset[str] = frozenset(),
) -> list[Path]:
    """Emit a package-per-class Python package for *bundle* into *out_dir*.

    Layout::

        out_dir/
          __init__.py          # re-exports <ClassName>
          _class.py            # class <ClassName>(<Bases>) + bound methods + dunders
          <method>.py          # one module per standalone @ClassName/<method>.m
          _private/
            __init__.py
            <helper>.py        # one module per @ClassName/private/<helper>.m
    """
    out_dir.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []
    cls_ident = _safe_ident(bundle.name)
    static_set = set(bundle.static_methods)
    priv_names = [name for name, _ in bundle.private_modules]
    aliases = dict(extra_symbol_aliases or {})

    # 1. Emit private helpers in `_private/`
    if bundle.private_modules:
        priv_dir = out_dir / "_private"
        priv_dir.mkdir(parents=True, exist_ok=True)
        priv_init = priv_dir / "__init__.py"
        priv_init.write_text(
            f'"""Auto-translated private helpers for @{bundle.name}."""\n',
            encoding="utf-8",
        )
        written.append(priv_init)
        for p_name, p_mod in bundle.private_modules:
            extra_imps, priv_aliases = _build_imports_for_module(
                p_mod,
                package_root=package_root,
                symbol_registry=symbol_registry,
                private_names=priv_names,
                private_import_prefix=".",
            )
            code = NumpyBackendVisitor(
                extra_imports=extra_imps,
                symbol_aliases=aliases,
                enclosing_class=bundle.name,
                private_aliases=priv_aliases,
                class_names=class_names,
                class_method_names=class_method_names,
                external_func_names=external_func_names,
            ).emit(p_mod)
            p_path = priv_dir / f"{_safe_ident(p_name)}.py"
            p_path.write_text(code, encoding="utf-8")
            written.append(p_path)

    # 2. Emit standalone method modules `<method>.py`
    for m_name, m_mod in bundle.method_modules:
        extra_imps, priv_aliases = _build_imports_for_module(
            m_mod,
            package_root=package_root,
            symbol_registry=symbol_registry,
            private_names=priv_names,
            private_import_prefix="._private",
        )
        m_aliases = dict(aliases)
        m_class_aliases: dict[str, str] = {}
        # In MATLAB, a bare call `foo(...)` inside a Static method `@Cls/foo.m`
        # resolves to the root workspace function `foo.m`, not recursive `Cls.foo`.
        if m_name in static_set and m_name in symbol_registry:
            mod_path, attr_name = symbol_registry[m_name]
            root_alias = f"_root_{_safe_ident(m_name)}"
            lazy_imp = f"from {package_root}._lazy import LazySymbol"
            if lazy_imp not in extra_imps:
                extra_imps.insert(0, lazy_imp)
            extra_imps.append(f"{root_alias} = LazySymbol({mod_path!r}, {attr_name!r})")
            m_aliases[m_name] = root_alias
        # When a method `@Cls/domain.m` shares its name with another class `@domain`,
        # static calls like `domain.merge(...)` inside the method must refer to the
        # class, not the local `def domain(...)` function.
        if m_name in class_names and m_name != bundle.name and m_name in symbol_registry:
            mod_path, attr_name = symbol_registry[m_name]
            cls_alias = f"_cls_{_safe_ident(m_name)}"
            lazy_imp = f"from {package_root}._lazy import LazySymbol"
            if lazy_imp not in extra_imps:
                extra_imps.insert(0, lazy_imp)
            extra_imps.append(f"{cls_alias} = LazySymbol({mod_path!r}, {attr_name!r})")
            m_class_aliases[m_name] = cls_alias

        code = NumpyBackendVisitor(
            extra_imports=extra_imps,
            symbol_aliases=m_aliases,
            enclosing_class=bundle.name,
            private_aliases=priv_aliases,
            class_names=class_names,
            class_method_names=class_method_names,
            external_func_names=external_func_names,
            class_aliases=m_class_aliases,
        ).emit(m_mod)
        m_path = out_dir / f"{_safe_ident(m_name)}.py"
        m_path.write_text(code, encoding="utf-8")
        written.append(m_path)

    # 3. Emit `_class.py` with direct base-class imports, classdef body, method bindings & dunders
    base_imports: list[str] = []
    base_names_excluded: set[str] = {bundle.name}
    for base in bundle.superclasses:
        if base == "handle":
            continue
        base_names_excluded.add(base)
        if base in base_class_imports:
            b_mod, b_attr = base_class_imports[base]
            base_imports.append(f"from {b_mod} import {b_attr} as {_safe_ident(base)}")

    if bundle.classdef_module is not None:
        extra_imps, priv_aliases = _build_imports_for_module(
            bundle.classdef_module,
            package_root=package_root,
            symbol_registry=symbol_registry,
            exclude_names=base_names_excluded,
            private_names=priv_names,
            private_import_prefix="._private",
        )
        class_src = NumpyBackendVisitor(
            extra_imports=(*base_imports, *extra_imps),
            symbol_aliases=aliases,
            enclosing_class=bundle.name,
            private_aliases=priv_aliases,
            class_names=class_names,
            class_method_names=class_method_names,
            external_func_names=external_func_names,
        ).emit(bundle.classdef_module)
        inline_methods = {
            fn.name
            for cls in bundle.classdef_module.classes
            for mb in cls.method_blocks
            for fn in mb.functions
        }
    else:
        raw_bases = [
            "ml.MatlabHandleObject" if b == "handle" else _safe_ident(b)
            for b in bundle.superclasses
        ]
        bases_str = ", ".join(raw_bases) or "ml.MatlabObject"
        header_lines = [
            f'"""Auto-translated MATLAB class @{bundle.name}."""',
            "",
            "from __future__ import annotations",
            "",
            "from typing import Any",
            "",
            "import matlab_runtime_numpy as ml",
            *base_imports,
            "",
            "",
            f"class {cls_ident}({bases_str}):",
            "    pass",
            "",
        ]
        class_src = "\n".join(header_lines)
        inline_methods = set()

    # Bind standalone method modules AFTER class definition (eliminates circular imports)
    bind_lines: list[str] = ["", "# --- Bound standalone @ClassName/*.m methods ---"]
    own_methods = set(inline_methods)
    for m_name, m_mod in bundle.method_modules:
        if not m_mod.functions:
            continue
        safe_m = _safe_ident(m_name)
        fn_name = _safe_ident(m_mod.functions[0].name)
        mod_alias = f"_m_{safe_m}"
        bind_lines.append(f"from . import {safe_m} as {mod_alias}")
        if m_name in static_set:
            bind_lines.append(f"{cls_ident}.{safe_m} = staticmethod({mod_alias}.{fn_name})")
        else:
            bind_lines.append(f"{cls_ident}.{safe_m} = {mod_alias}.{fn_name}")
        own_methods.add(m_name)

    # Wire Python operator dunders for methods defined on this class
    dunder_lines = _dunder_lines_for_methods(cls_ident, own_methods)
    if dunder_lines:
        bind_lines.append("")
        bind_lines.append("# --- Auto-wired Python operator dunders ---")
        bind_lines.extend(dunder_lines)

    class_path = out_dir / "_class.py"
    full_class_src = class_src.rstrip() + "\n" + "\n".join(bind_lines) + "\n"
    class_path.write_text(full_class_src, encoding="utf-8")
    written.append(class_path)

    # 4. Emit `__init__.py` re-exporting the class
    init_lines = [
        f'"""Auto-translated package for MATLAB class @{bundle.name}."""',
        "",
        f"from ._class import {cls_ident}",
        "",
        f'__all__ = ["{cls_ident}"]',
        "",
    ]
    init_path = out_dir / "__init__.py"
    init_path.write_text("\n".join(init_lines), encoding="utf-8")
    written.append(init_path)

    return written
