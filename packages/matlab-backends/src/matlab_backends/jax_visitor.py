"""IR-to-JAX code-generation visitor (``JaxBackendVisitor``) for pure numerical kernels."""

from __future__ import annotations

import keyword
from collections.abc import Mapping, Sequence
from pathlib import Path

from matlab_ir import (
    AmbiguousAccess,
    AnonymousFunc,
    Assign,
    BinaryOp,
    Call,
    CharLiteral,
    ColonExpr,
    EndIndex,
    Expr,
    ExprStmt,
    FieldAccess,
    ForLoop,
    FuncHandle,
    FunctionDef,
    Identifier,
    IfStmt,
    IgnoredOutput,
    IndexAccess,
    JumpStmt,
    MatlabSymbolTable,
    MatrixLiteral,
    Module,
    NumberLiteral,
    Stmt,
    StringLiteral,
    UnaryOp,
    WhileLoop,
    lower_file,
    lower_source,
)

_BUILTIN_CONSTANTS: frozenset[str] = frozenset({"eps", "pi", "inf", "Inf", "nan", "NaN"})

_JAX_BUILTINS: frozenset[str] = frozenset(
    {
        "abs", "conj", "cos", "cumsum", "exp", "eye", "fft", "fliplr", "flipud", "floor",
        "ifft", "imag", "isreal", "linsolve", "linspace", "max", "min", "mod", "ones",
        "real", "repmat", "sin", "size", "sqrt", "sum", "warning", "zeros",
    }
)

_BINARY_OP_MAP: dict[str, str] = {
    "+": "jl.jl_add",
    "-": "jl.jl_sub",
    "*": "jl.jl_mtimes",
    ".*": "jl.jl_times",
    "/": "jl.jl_mrdivide",
    "./": "jl.jl_rdivide",
    "\\": "jl.jl_mldivide",
    ".\\": "jl.jl_ldivide",
    "^": "jl.jl_mpower",
    ".^": "jl.jl_power",
    "==": "jl.jl_eq",
    "~=": "jl.jl_ne",
    "<": "jl.jl_lt",
    "<=": "jl.jl_le",
    ">": "jl.jl_gt",
    ">=": "jl.jl_ge",
    "&": "jl.jl_and",
    "|": "jl.jl_or",
}

_UNARY_OP_MAP: dict[str, str] = {
    "-": "jl.jl_neg",
    "+": "jl.jl_pos",
    "~": "jl.jl_not",
    "'": "jl.jl_ctranspose",
    ".'": "jl.jl_transpose",
}


def _safe_ident(name: str) -> str:
    return f"{name}_" if keyword.iskeyword(name) else name


def _format_number(lit: NumberLiteral) -> str:
    raw = lit.raw
    if lit.is_imaginary:
        base = raw[:-1].replace("d", "e").replace("D", "e")
        if base.endswith("."):
            base += "0"
        return f"{base}j"
    cleaned = raw.replace("d", "e").replace("D", "e")
    if cleaned.endswith("."):
        cleaned += "0"
    if cleaned.startswith("."):
        cleaned = "0" + cleaned
    return cleaned


class JaxBackendVisitor:
    """Emit pure functional JAX code from ``matlab-ir`` numerical kernels.

    Indexed updates ``a(i, j) = v`` lower to immutable functional updates
    ``a = jl.jl_set(a, v, i, j)`` backed by JAX ``.at[...].set(...)``, making
    fixed-degree Chebyshev transforms, differentiation recurrences, and Clenshaw
    evaluation differentiable with ``jax.grad``.
    """

    def __init__(
        self,
        *,
        extra_imports: Sequence[str] = (),
        symbol_aliases: Mapping[str, str] | None = None,
    ) -> None:
        self._extra_imports = tuple(extra_imports)
        self._symbol_aliases: dict[str, str] = dict(symbol_aliases or {})
        self._lines: list[str] = []
        self._indent: int = 0
        self._local_vars_stack: list[set[str]] = [set()]
        self._out_args_stack: list[tuple[str, ...]] = []
        self._end_target_stack: list[str] = []
        self._local_funcs: set[str] = set()

    def emit(self, module: Module) -> str:
        """Lower *module* to pure functional JAX Python source code."""
        self._lines = []
        self._indent = 0
        self._local_funcs = {fn.name for fn in module.functions}

        header = (
            f'"""Auto-translated from {module.source_path} via matlab-backends (JAX)."""'
            if module.source_path
            else f'"""Auto-translated MATLAB module {module.name!r} via matlab-backends (JAX)."""'
        )
        self._emit(header)
        self._emit("")
        self._emit("from __future__ import annotations")
        self._emit("")
        self._emit("from typing import Any")
        self._emit("")
        self._emit("import matlab_backends.jax_runtime as jl")
        for imp in self._extra_imports:
            self._emit(imp)
        self._emit("")
        self._emit("_UNSET: Any = object()")
        self._emit("")

        for fn in module.functions:
            self._emit_function(fn)
            self._emit("")

        return "\n".join(self._lines).rstrip() + "\n"

    def _emit(self, line: str) -> None:
        self._lines.append("" if line == "" else "    " * self._indent + line)

    @property
    def _local_vars(self) -> set[str]:
        return self._local_vars_stack[-1]

    def _emit_function(self, fn: FunctionDef) -> None:
        fn_name = _safe_ident(fn.name.replace(".", "_"))
        params_code: list[str] = []
        positional_names: list[str] = []
        unused_idx = 0
        for p in fn.in_args:
            if p == "varargin":
                params_code.append("*varargin: Any")
            elif p == "~":
                uname = f"_unused_{unused_idx}"
                unused_idx += 1
                params_code.append(f"{uname}: Any = _UNSET")
                positional_names.append(uname)
            else:
                sname = _safe_ident(p)
                params_code.append(f"{sname}: Any = _UNSET")
                positional_names.append(sname)

        self._emit(f"def {fn_name}({', '.join(params_code)}) -> Any:")
        self._indent += 1

        scope_vars = {p for p in fn.in_args if p != "~"} | {o for o in fn.out_args if o != "~"}
        self._local_vars_stack.append(scope_vars)
        self._out_args_stack.append(fn.out_args)

        if fn.uses_nargin:
            pos_tuple = ", ".join(positional_names)
            if len(positional_names) == 1:
                pos_tuple += ","
            self._emit(f"_nargin = len([_a for _a in ({pos_tuple}) if _a is not _UNSET])")

        in_set = set(fn.in_args)
        for out_name in fn.out_args:
            if out_name != "~" and out_name not in in_set:
                self._emit(f"{_safe_ident(out_name)} = jl.jl_empty()")

        for nf in fn.nested_functions:
            self._emit_function(nf)
            self._emit("")

        for stmt in fn.body:
            self._emit_stmt(stmt)

        self._emit_return_line()
        self._out_args_stack.pop()
        self._local_vars_stack.pop()
        self._indent -= 1

    def _emit_return_line(self) -> None:
        out_args = self._out_args_stack[-1] if self._out_args_stack else ()
        if not out_args:
            self._emit("return None")
            return
        rendered = ["jl.jl_empty()" if o == "~" else _safe_ident(o) for o in out_args]
        if len(rendered) == 1:
            self._emit(f"return {rendered[0]}")
        else:
            self._emit(f"return jl.jl_return({', '.join(rendered)})")

    def _emit_stmt(self, stmt: Stmt) -> None:
        if isinstance(stmt, Assign):
            self._emit_assign(stmt)
        elif isinstance(stmt, ExprStmt):
            self._emit(self._expr(stmt.expr))
        elif isinstance(stmt, IfStmt):
            self._emit(f"if jl.jl_bool({self._expr(stmt.condition)}):")
            self._emit_block(stmt.then_body)
            for br in stmt.elseif_branches:
                self._emit(f"elif jl.jl_bool({self._expr(br.condition)}):")
                self._emit_block(br.body)
            if stmt.else_body:
                self._emit("else:")
                self._emit_block(stmt.else_body)
        elif isinstance(stmt, ForLoop):
            var = _safe_ident(stmt.var)
            self._local_vars.add(stmt.var)
            self._emit(f"for {var} in jl.jl_iter({self._expr(stmt.iterable)}):")
            self._emit_block(stmt.body)
        elif isinstance(stmt, WhileLoop):
            self._emit(f"while jl.jl_bool({self._expr(stmt.condition)}):")
            self._emit_block(stmt.body)
        elif isinstance(stmt, JumpStmt):
            if stmt.kind == "break":
                self._emit("break")
            elif stmt.kind == "continue":
                self._emit("continue")
            else:
                self._emit_return_line()

    def _emit_block(self, stmts: tuple[Stmt, ...]) -> None:
        self._indent += 1
        if not stmts:
            self._emit("pass")
        else:
            for s in stmts:
                self._emit_stmt(s)
        self._indent -= 1

    def _emit_assign(self, stmt: Assign) -> None:
        if stmt.is_multi and len(stmt.targets) > 1:
            n_out = len(stmt.targets)
            rhs = self._expr_with_nargout(stmt.value, n_out)
            tmps = [f"_out_{i}" for i in range(n_out)]
            self._emit(f"{', '.join(tmps)} = {rhs}")
            for target, tmp in zip(stmt.targets, tmps, strict=True):
                if not isinstance(target, IgnoredOutput):
                    self._emit_single_assign(target, tmp)
            return

        target = stmt.targets[0]
        rhs = self._expr(stmt.value)
        if isinstance(target, IgnoredOutput):
            self._emit(f"_ = {rhs}")
            return
        self._emit_single_assign(target, rhs)

    def _emit_single_assign(self, target: Expr, rhs_code: str) -> None:
        if isinstance(target, Identifier):
            self._local_vars.add(target.name)
            self._emit(f"{_safe_ident(target.name)} = {rhs_code}")
            return
        if isinstance(target, IndexAccess):
            base = self._expr(target.target)
            self._end_target_stack.append(base)
            try:
                idx_code = ", ".join(self._expr(i) for i in target.indices)
            finally:
                self._end_target_stack.pop()
            self._emit(f"{base} = jl.jl_set({base}, {rhs_code}, {idx_code})")
            return
        self._emit(f"{self._expr(target)} = {rhs_code}")

    def _expr_with_nargout(self, expr: Expr, n_out: int) -> str:
        if isinstance(expr, Call):
            callee = self._resolve_callee(expr)
            args = ", ".join(self._expr(a) for a in expr.args)
            if args:
                return f"jl.jl_call_nargout({n_out}, {callee}, {args})"
            return f"jl.jl_call_nargout({n_out}, {callee})"
        return self._expr(expr)

    def _resolve_callee(self, call: Call) -> str:
        target = call.target
        if isinstance(target, Identifier):
            name = target.name
            if name in self._symbol_aliases:
                return self._symbol_aliases[name]
            if name in self._local_funcs or name in self._local_vars:
                return _safe_ident(name)
            if call.resolution == "builtin" or name in _JAX_BUILTINS:
                return f"jl.{name}"
            return _safe_ident(name)
        if isinstance(target, FieldAccess):
            return f"{self._expr(target.target)}.{_safe_ident(target.field)}"
        return self._expr(target)

    def _expr(self, expr: Expr) -> str:
        if isinstance(expr, Identifier):
            name = expr.name
            if name == "nargout":
                return "jl.nargout()"
            if name == "nargin":
                return "_nargin"
            if name in self._symbol_aliases and name not in self._local_vars:
                return self._symbol_aliases[name]
            if name in _BUILTIN_CONSTANTS and name not in self._local_vars:
                return f"jl.{name}"
            return _safe_ident(name)
        if isinstance(expr, NumberLiteral):
            return _format_number(expr)
        if isinstance(expr, (CharLiteral, StringLiteral)):
            return repr(expr.value)
        if isinstance(expr, IgnoredOutput):
            return "None"
        if isinstance(expr, ColonExpr):
            if expr.start is None and expr.stop is None:
                return "jl.ML_COLON"
            assert expr.start is not None and expr.stop is not None
            if expr.step is None:
                return f"jl.jl_colon({self._expr(expr.start)}, {self._expr(expr.stop)})"
            return (
                f"jl.jl_colon({self._expr(expr.start)}, {self._expr(expr.stop)}, "
                f"{self._expr(expr.step)})"
            )
        if isinstance(expr, EndIndex):
            target = self._end_target_stack[-1] if self._end_target_stack else "None"
            dim = expr.dim if expr.dim is not None else 0
            total = expr.total_dims if expr.total_dims is not None else 1
            return f"jl.jl_end({target}, {dim}, {total})"
        if isinstance(expr, UnaryOp):
            return f"{_UNARY_OP_MAP[expr.op]}({self._expr(expr.operand)})"
        if isinstance(expr, BinaryOp):
            if expr.op == "&&":
                lhs_s, rhs_s = self._expr(expr.left), self._expr(expr.right)
                return f"(jl.jl_bool({lhs_s}) and jl.jl_bool({rhs_s}))"
            if expr.op == "||":
                lhs_s, rhs_s = self._expr(expr.left), self._expr(expr.right)
                return f"(jl.jl_bool({lhs_s}) or jl.jl_bool({rhs_s}))"
            return f"{_BINARY_OP_MAP[expr.op]}({self._expr(expr.left)}, {self._expr(expr.right)})"
        if isinstance(expr, MatrixLiteral):
            if not expr.rows:
                return "jl.jl_empty()"
            row_codes: list[str] = []
            for row in expr.rows:
                if len(row) == 1:
                    row_codes.append(self._expr(row[0]))
                else:
                    row_codes.append(f"jl.jl_horzcat({', '.join(self._expr(e) for e in row)})")
            if len(row_codes) == 1:
                return f"jl.jl_array({row_codes[0]})" if len(expr.rows[0]) == 1 else row_codes[0]
            return f"jl.jl_vertcat({', '.join(row_codes)})"
        if isinstance(expr, AnonymousFunc):
            params = ", ".join(
                f"_u{i}" if p == "~" else _safe_ident(p) for i, p in enumerate(expr.params)
            )
            return f"(lambda {params}: {self._expr(expr.body)})"
        if isinstance(expr, FuncHandle):
            if expr.target in _JAX_BUILTINS:
                return f"jl.{expr.target}"
            return _safe_ident(expr.target)
        if isinstance(expr, FieldAccess):
            return f"{self._expr(expr.target)}.{_safe_ident(expr.field)}"
        if isinstance(expr, Call):
            callee = self._resolve_callee(expr)
            args = ", ".join(self._expr(a) for a in expr.args)
            return f"{callee}({args})"
        if isinstance(expr, IndexAccess):
            target_code = self._expr(expr.target)
            self._end_target_stack.append(target_code)
            try:
                indices_code = ", ".join(self._expr(i) for i in expr.indices)
            finally:
                self._end_target_stack.pop()
            return f"jl.jl_get({target_code}, {indices_code})"
        if isinstance(expr, AmbiguousAccess):
            args = ", ".join(self._expr(a) for a in expr.args)
            return f"{self._expr(expr.target)}({args})"
        msg = f"Unsupported IR expression node in JAX backend: {type(expr).__name__}"
        raise TypeError(msg)


def emit_jax_module(
    module: Module,
    *,
    extra_imports: Sequence[str] = (),
    symbol_aliases: Mapping[str, str] | None = None,
) -> str:
    """Emit pure functional JAX code from an already-lowered ``Module`` IR."""
    return JaxBackendVisitor(
        extra_imports=extra_imports,
        symbol_aliases=symbol_aliases,
    ).emit(module)


def translate_source_jax(
    source: str,
    *,
    module_name: str = "<anonymous>",
    symbol_table: MatlabSymbolTable | None = None,
    extra_imports: Sequence[str] = (),
    symbol_aliases: Mapping[str, str] | None = None,
) -> str:
    """Parse, lower, resolve, tag, and emit pure JAX code from MATLAB source text."""
    mod = lower_source(source, module_name=module_name, symbol_table=symbol_table)
    return emit_jax_module(mod, extra_imports=extra_imports, symbol_aliases=symbol_aliases)


def translate_file_jax(
    path: Path | str,
    *,
    symbol_table: MatlabSymbolTable | None = None,
    extra_imports: Sequence[str] = (),
    symbol_aliases: Mapping[str, str] | None = None,
) -> str:
    """Parse, lower, resolve, tag, and emit pure JAX code from a MATLAB ``.m`` file."""
    mod = lower_file(path, symbol_table=symbol_table)
    return emit_jax_module(mod, extra_imports=extra_imports, symbol_aliases=symbol_aliases)
