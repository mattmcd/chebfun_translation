"""NumPy/SciPy code-generation visitor lowering ``matlab-ir`` to readable Python."""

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
    CellLiteral,
    CharLiteral,
    ClassDef,
    ColonExpr,
    CommandStmt,
    DynamicFieldAccess,
    EndIndex,
    Expr,
    ExprStmt,
    FieldAccess,
    ForLoop,
    FuncHandle,
    FunctionDef,
    GlobalStmt,
    Identifier,
    IfStmt,
    IgnoredOutput,
    IndexAccess,
    JumpStmt,
    MatlabSymbolTable,
    MatrixLiteral,
    MetaclassQuery,
    Module,
    NumberLiteral,
    PersistentStmt,
    SpmdStmt,
    Stmt,
    StringLiteral,
    SuperclassAccess,
    SwitchStmt,
    TryStmt,
    UnaryOp,
    WhileLoop,
    lower_file,
    lower_source,
)

_BUILTIN_CONSTANTS: frozenset[str] = frozenset(
    {"eps", "pi", "inf", "Inf", "nan", "NaN", "true", "false"}
)

_RUNTIME_BUILTINS: frozenset[str] = frozenset(
    {
        "abs", "all", "any", "bsxfun", "ceil", "cell", "chebcoeffs", "conj", "cos", "cumsum",
        "diff", "disp", "double", "eps", "error", "exp", "eye", "feval", "fft", "find", "fix",
        "flip", "fliplr", "flipud", "floor", "fprintf", "ifft", "imag", "isa", "iscell",
        "ischar", "isempty", "isfinite", "isinf", "islogical", "isnan", "isnumeric", "isreal",
        "isstruct", "kron", "length", "linspace", "linsolve", "log", "log10", "log2",
        "logical", "max", "mean", "min", "minandmax", "mod", "ndims", "norm", "numel", "ones",
        "prod", "qr", "real", "rem", "repmat", "reshape", "roots", "round", "sign", "sin",
        "size", "sort", "sprintf", "sqrt", "strcmp", "strcmpi", "struct", "sum", "svd", "tan",
        "warning", "zeros",
    }
)

_OP_FUNC_HANDLES: dict[str, str] = {
    "plus": "ml.ml_add",
    "minus": "ml.ml_sub",
    "uminus": "ml.ml_neg",
    "uplus": "ml.ml_pos",
    "times": "ml.ml_times",
    "mtimes": "ml.ml_mtimes",
    "rdivide": "ml.ml_rdivide",
    "ldivide": "ml.ml_ldivide",
    "mrdivide": "ml.ml_mrdivide",
    "mldivide": "ml.ml_mldivide",
    "power": "ml.ml_power",
    "mpower": "ml.ml_mpower",
    "eq": "ml.ml_eq",
    "ne": "ml.ml_ne",
    "lt": "ml.ml_lt",
    "le": "ml.ml_le",
    "gt": "ml.ml_gt",
    "ge": "ml.ml_ge",
    "and": "ml.ml_and",
    "or": "ml.ml_or",
    "not": "ml.ml_not",
    "transpose": "ml.ml_transpose",
    "ctranspose": "ml.ml_ctranspose",
}

_BINARY_OP_MAP: dict[str, str] = {
    "+": "ml.ml_add",
    "-": "ml.ml_sub",
    "*": "ml.ml_mtimes",
    ".*": "ml.ml_times",
    "/": "ml.ml_mrdivide",
    "./": "ml.ml_rdivide",
    "\\": "ml.ml_mldivide",
    ".\\": "ml.ml_ldivide",
    "^": "ml.ml_mpower",
    ".^": "ml.ml_power",
    "==": "ml.ml_eq",
    "~=": "ml.ml_ne",
    "<": "ml.ml_lt",
    "<=": "ml.ml_le",
    ">": "ml.ml_gt",
    ">=": "ml.ml_ge",
    "&": "ml.ml_and",
    "|": "ml.ml_or",
}

_UNARY_OP_MAP: dict[str, str] = {
    "-": "ml.ml_neg",
    "+": "ml.ml_pos",
    "~": "ml.ml_not",
    "'": "ml.ml_ctranspose",
    ".'": "ml.ml_transpose",
}


def _safe_ident(name: str) -> str:
    """Escape Python keywords (notably MATLAB's ``pass`` test output variable)."""
    if keyword.iskeyword(name):
        return f"{name}_"
    return name


def _format_number(lit: NumberLiteral) -> str:
    raw = lit.raw
    if raw.lower().startswith(("0x", "0b")):
        # Strip MATLAB typed suffix like u8 / s32 if present
        cleaned = raw.rstrip("uUsS0123456789") if any(c in raw[2:] for c in "uUsS") else raw
        return cleaned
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


class NumpyBackendVisitor:
    """Emit readable, executable Python/NumPy source code from a ``matlab-ir`` ``Module``."""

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
        """Lower *module* to a complete Python source module string."""
        self._lines = []
        self._indent = 0
        self._local_funcs = {fn.name for fn in module.functions}

        header_comment = (
            f'"""Auto-translated from {module.source_path} via matlab-backends (NumPy)."""'
            if module.source_path
            else f'"""Auto-translated MATLAB module {module.name!r} via matlab-backends (NumPy)."""'
        )
        self._emit(header_comment)
        self._emit("")
        self._emit("from __future__ import annotations")
        self._emit("")
        self._emit("from typing import Any")
        self._emit("")
        self._emit("import matlab_runtime_numpy as ml")
        for imp in self._extra_imports:
            self._emit(imp)
        self._emit("")
        self._emit("_UNSET: Any = object()")
        self._emit("")

        for cls in module.classes:
            self._emit_class(cls)
            self._emit("")

        for fn in module.functions:
            self._emit_function(fn)
            self._emit("")

        if module.statements:
            self._local_vars_stack.append(set())
            for stmt in module.statements:
                self._emit_stmt(stmt)
            self._local_vars_stack.pop()
            self._emit("")

        return "\n".join(self._lines).rstrip() + "\n"

    # ------------------------------------------------------------------
    # Indentation helpers
    # ------------------------------------------------------------------

    def _emit(self, line: str) -> None:
        if line == "":
            self._lines.append("")
        else:
            self._lines.append("    " * self._indent + line)

    @property
    def _local_vars(self) -> set[str]:
        return self._local_vars_stack[-1]

    # ------------------------------------------------------------------
    # Classes & Functions
    # ------------------------------------------------------------------

    def _emit_class(self, cls: ClassDef) -> None:
        bases = ", ".join(_safe_ident(b) for b in cls.superclasses) or "ml.MatlabObject"
        self._emit(f"class {_safe_ident(cls.name)}({bases}):")
        self._indent += 1

        # Emit default property values on __init__ if no explicit constructor exists
        has_ctor = any(
            fn.name == cls.name for mb in cls.method_blocks for fn in mb.functions
        )
        all_props = [p for pb in cls.property_blocks for p in pb.properties]
        if all_props and not has_ctor:
            self._emit("def __init__(self) -> None:")
            self._indent += 1
            for prop in all_props:
                default_expr = (
                    self._expr(prop.default) if prop.default is not None else "ml.ml_empty()"
                )
                self._emit(f"self.{_safe_ident(prop.name)} = {default_expr}")
            self._indent -= 1
            self._emit("")

        emitted_any = bool(all_props and not has_ctor)
        for mb in cls.method_blocks:
            is_static = any(
                a.name == "Static"
                and not a.negated
                and (
                    a.value is None
                    or (isinstance(a.value, Identifier) and a.value.name.lower() == "true")
                    or (isinstance(a.value, NumberLiteral) and a.value.raw == "1")
                )
                for a in mb.attributes
            )
            for fn in mb.functions:
                if is_static:
                    self._emit("@staticmethod")
                self._emit_function(fn, is_method=not is_static)
                self._emit("")
                emitted_any = True

        if not emitted_any:
            self._emit("pass")
        self._indent -= 1

    def _emit_function(self, fn: FunctionDef, *, is_method: bool = False) -> None:
        fn_name = _safe_ident(fn.name.replace(".", "_"))
        params_code: list[str] = []
        positional_names: list[str] = []
        has_varargin = False
        unused_idx = 0

        for idx, p in enumerate(fn.in_args):
            if p == "varargin":
                params_code.append("*varargin: Any")
                has_varargin = True
            elif p == "~":
                uname = f"_unused_{unused_idx}"
                unused_idx += 1
                params_code.append(f"{uname}: Any = _UNSET")
                positional_names.append(uname)
            else:
                sname = _safe_ident(p)
                if is_method and idx == 0:
                    params_code.append(f"{sname}: Any")
                else:
                    params_code.append(f"{sname}: Any = _UNSET")
                positional_names.append(sname)

        self._emit(f"def {fn_name}({', '.join(params_code)}) -> Any:")
        self._indent += 1

        scope_vars = {p for p in fn.in_args if p != "~"} | {
            o for o in fn.out_args if o != "~"
        }
        self._local_vars_stack.append(scope_vars)
        self._out_args_stack.append(fn.out_args)

        # Compute _nargin (avoid `sum(...)` which collides with MATLAB `function ... = sum(...)`)
        if fn.uses_nargin:
            pos_tuple = ", ".join(positional_names)
            if len(positional_names) == 1:
                pos_tuple += ","
            base_expr = f"len([_a for _a in ({pos_tuple}) if _a is not _UNSET])"
            if has_varargin:
                self._emit(f"_nargin = {base_expr} + len(varargin)")
            else:
                self._emit(f"_nargin = {base_expr}")

        # Convert varargin tuple to 1-based MATLAB cell if referenced
        if has_varargin:
            self._emit("varargin_cell = [list(varargin)]")

        # Copy-on-Write guards from Phase 3 Semantics Tagging Pass
        for mp in fn.mutated_params:
            smp = _safe_ident(mp)
            self._emit(f"if {smp} is not _UNSET:")
            self._indent += 1
            self._emit(f"{smp} = ml.ml_copy({smp})")
            self._indent -= 1

        # Pre-initialize outputs not already in input parameters
        in_set = set(fn.in_args)
        for out_name in fn.out_args:
            if out_name != "~" and out_name not in in_set:
                self._emit(f"{_safe_ident(out_name)} = ml.ml_empty()")

        # Nested functions
        for nf in fn.nested_functions:
            self._emit_function(nf)
            self._emit("")

        for stmt in fn.body:
            self._emit_stmt(stmt)

        # Implicit return at end of function
        self._emit_return_line()

        self._out_args_stack.pop()
        self._local_vars_stack.pop()
        self._indent -= 1

    def _emit_return_line(self) -> None:
        if not self._out_args_stack:
            self._emit("return None")
            return
        out_args = self._out_args_stack[-1]
        if not out_args:
            self._emit("return None")
            return
        rendered = [
            "ml.ml_empty()" if o == "~" else _safe_ident(o)
            for o in out_args
        ]
        if len(rendered) == 1:
            self._emit(f"return {rendered[0]}")
        else:
            self._emit(f"return ml.ml_return({', '.join(rendered)})")

    # ------------------------------------------------------------------
    # Statements
    # ------------------------------------------------------------------

    def _emit_stmt(self, stmt: Stmt) -> None:
        if isinstance(stmt, Assign):
            self._emit_assign(stmt)
        elif isinstance(stmt, ExprStmt):
            self._emit(self._expr(stmt.expr))
        elif isinstance(stmt, IfStmt):
            self._emit(f"if ml.ml_bool({self._expr(stmt.condition)}):")
            self._emit_block(stmt.then_body)
            for br in stmt.elseif_branches:
                self._emit(f"elif ml.ml_bool({self._expr(br.condition)}):")
                self._emit_block(br.body)
            if stmt.else_body:
                self._emit("else:")
                self._emit_block(stmt.else_body)
        elif isinstance(stmt, SwitchStmt):
            self._emit(f"_switch_val = {self._expr(stmt.expr)}")
            for i, case in enumerate(stmt.cases):
                kw = "if" if i == 0 else "elif"
                if isinstance(case.expr, CellLiteral):
                    checks = " or ".join(
                        f"ml.ml_bool(ml.ml_eq(_switch_val, {self._expr(e)}))"
                        for row in case.expr.rows
                        for e in row
                    )
                    self._emit(f"{kw} {checks or 'False'}:")
                else:
                    self._emit(
                        f"{kw} ml.ml_bool(ml.ml_eq(_switch_val, {self._expr(case.expr)})):"
                    )
                self._emit_block(case.body)
            if stmt.otherwise_body:
                self._emit("else:")
                self._emit_block(stmt.otherwise_body)
        elif isinstance(stmt, ForLoop):
            var = _safe_ident(stmt.var)
            self._local_vars.add(stmt.var)
            self._emit(f"for {var} in ml.ml_iter({self._expr(stmt.iterable)}):")
            self._emit_block(stmt.body)
        elif isinstance(stmt, WhileLoop):
            self._emit(f"while ml.ml_bool({self._expr(stmt.condition)}):")
            self._emit_block(stmt.body)
        elif isinstance(stmt, TryStmt):
            self._emit("try:")
            self._emit_block(stmt.try_body)
            catch_name = _safe_ident(stmt.catch_var) if stmt.catch_var else "_exc"
            if stmt.catch_var:
                self._local_vars.add(stmt.catch_var)
            self._emit(f"except Exception as {catch_name}:")
            self._emit_block(stmt.catch_body)
        elif isinstance(stmt, SpmdStmt):
            self._emit_block(stmt.body)
        elif isinstance(stmt, GlobalStmt):
            names = ", ".join(_safe_ident(n) for n in stmt.names)
            self._local_vars.update(stmt.names)
            self._emit(f"global {names}")
        elif isinstance(stmt, PersistentStmt):
            self._local_vars.update(stmt.names)
            self._emit(f"# persistent {', '.join(stmt.names)}")
        elif isinstance(stmt, JumpStmt):
            if stmt.kind == "break":
                self._emit("break")
            elif stmt.kind == "continue":
                self._emit("continue")
            else:
                self._emit_return_line()
        elif isinstance(stmt, CommandStmt):
            args_str = ", ".join(repr(a) for a in stmt.args)
            self._emit(f"# command: {stmt.command} {' '.join(stmt.args)}")
            if stmt.command in self._symbol_aliases:
                self._emit(f"{self._symbol_aliases[stmt.command]}({args_str})")
            elif stmt.command in _RUNTIME_BUILTINS:
                self._emit(f"ml.{stmt.command}({args_str})")

    def _emit_block(self, stmts: tuple[Stmt, ...]) -> None:
        self._indent += 1
        if not stmts:
            self._emit("pass")
        else:
            for stmt in stmts:
                self._emit_stmt(stmt)
        self._indent -= 1

    def _emit_assign(self, stmt: Assign) -> None:
        if stmt.is_multi and len(stmt.targets) > 1:
            n_out = len(stmt.targets)
            rhs = self._expr_with_nargout(stmt.value, n_out)
            tmp_names = [f"_out_{i}" for i in range(n_out)]
            self._emit(f"{', '.join(tmp_names)} = {rhs}")
            for target, tmp in zip(stmt.targets, tmp_names, strict=True):
                if isinstance(target, IgnoredOutput):
                    continue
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

        if isinstance(target, FieldAccess):
            base = self._expr(target.target)
            # Auto-initialize MATLAB struct on assignment to unbound id (`data.vscale = ...`)
            if isinstance(target.target, Identifier) and target.target.name not in self._local_vars:
                self._local_vars.add(target.target.name)
                self._emit(f"{base} = ml.MatlabStruct()")
            self._emit(f"{base}.{_safe_ident(target.field)} = {rhs_code}")
            return

        if isinstance(target, DynamicFieldAccess):
            base = self._expr(target.target)
            field_expr = self._expr(target.field_expr)
            self._emit(f"setattr({base}, str({field_expr}), {rhs_code})")
            return

        if isinstance(target, IndexAccess):
            base = self._expr(target.target)
            if isinstance(target.target, Identifier) and target.target.name not in self._local_vars:
                self._local_vars.add(target.target.name)
                self._emit(f"{base} = ml.ml_empty()")
            self._end_target_stack.append(base)
            try:
                idx_code = ", ".join(self._expr(i) for i in target.indices)
            finally:
                self._end_target_stack.pop()
            setter = "ml.ml_cell_set" if target.is_cell else "ml.ml_set"
            self._emit(f"{base} = {setter}({base}, {rhs_code}, {idx_code})")
            return

        self._emit(f"{self._expr(target)} = {rhs_code}")

    # ------------------------------------------------------------------
    # Expressions
    # ------------------------------------------------------------------

    def _expr_with_nargout(self, expr: Expr, n_out: int) -> str:
        if isinstance(expr, Call):
            callee = self._resolve_callee(expr)
            args = ", ".join(self._expr(a) for a in expr.args)
            if args:
                return f"ml.ml_call_nargout({n_out}, {callee}, {args})"
            return f"ml.ml_call_nargout({n_out}, {callee})"
        return self._expr(expr)

    def _resolve_callee(self, call: Call) -> str:
        target = call.target
        if isinstance(target, Identifier):
            name = target.name
            if name in self._symbol_aliases:
                return self._symbol_aliases[name]
            if name in self._local_funcs or name in self._local_vars:
                return _safe_ident(name)
            if call.resolution == "builtin" or name in _RUNTIME_BUILTINS:
                return f"ml.{name}"
            return _safe_ident(name)
        if isinstance(target, FieldAccess):
            dotted = self._dotted_name(target)
            if dotted and dotted in self._symbol_aliases:
                return self._symbol_aliases[dotted]
            return f"{self._expr(target.target)}.{_safe_ident(target.field)}"
        return self._expr(target)

    @staticmethod
    def _dotted_name(expr: Expr) -> str | None:
        parts: list[str] = []
        cur: Expr = expr
        while isinstance(cur, FieldAccess):
            parts.append(cur.field)
            cur = cur.target
        if isinstance(cur, Identifier):
            parts.append(cur.name)
            parts.reverse()
            return ".".join(parts)
        return None

    def _expr(self, expr: Expr) -> str:
        if isinstance(expr, Identifier):
            name = expr.name
            if name == "nargout":
                return "ml.nargout()"
            if name == "nargin":
                return "_nargin"
            if name in self._symbol_aliases and name not in self._local_vars:
                return self._symbol_aliases[name]
            if name in _BUILTIN_CONSTANTS and name not in self._local_vars:
                return f"ml.{name}"
            return _safe_ident(name)

        if isinstance(expr, NumberLiteral):
            return _format_number(expr)

        if isinstance(expr, CharLiteral):
            return repr(expr.value)

        if isinstance(expr, StringLiteral):
            return repr(expr.value)

        if isinstance(expr, IgnoredOutput):
            return "None"

        if isinstance(expr, ColonExpr):
            if expr.start is None and expr.stop is None:
                return "ml.ML_COLON"
            assert expr.start is not None and expr.stop is not None
            start_s = self._expr(expr.start)
            stop_s = self._expr(expr.stop)
            if expr.step is None:
                return f"ml.ml_colon({start_s}, {stop_s})"
            step_s = self._expr(expr.step)
            return f"ml.ml_colon({start_s}, {stop_s}, {step_s})"

        if isinstance(expr, EndIndex):
            target = self._end_target_stack[-1] if self._end_target_stack else "None"
            dim = expr.dim if expr.dim is not None else 0
            total = expr.total_dims if expr.total_dims is not None else 1
            return f"ml.ml_end({target}, {dim}, {total})"

        if isinstance(expr, UnaryOp):
            helper = _UNARY_OP_MAP[expr.op]
            return f"{helper}({self._expr(expr.operand)})"

        if isinstance(expr, BinaryOp):
            if expr.op == "&&":
                lhs_s, rhs_s = self._expr(expr.left), self._expr(expr.right)
                return f"(ml.ml_bool({lhs_s}) and ml.ml_bool({rhs_s}))"
            if expr.op == "||":
                lhs_s, rhs_s = self._expr(expr.left), self._expr(expr.right)
                return f"(ml.ml_bool({lhs_s}) or ml.ml_bool({rhs_s}))"
            helper = _BINARY_OP_MAP[expr.op]
            return f"{helper}({self._expr(expr.left)}, {self._expr(expr.right)})"

        if isinstance(expr, MatrixLiteral):
            if not expr.rows:
                return "ml.ml_empty()"
            row_codes: list[str] = []
            for row in expr.rows:
                if len(row) == 1:
                    row_codes.append(self._expr(row[0]))
                else:
                    elems = ", ".join(self._expr(e) for e in row)
                    row_codes.append(f"ml.ml_horzcat({elems})")
            if len(row_codes) == 1:
                return f"ml.ml_array({row_codes[0]})" if len(expr.rows[0]) == 1 else row_codes[0]
            return f"ml.ml_vertcat({', '.join(row_codes)})"

        if isinstance(expr, CellLiteral):
            if not expr.rows:
                return "ml.ml_cell()"
            rows_s = ", ".join(
                "(" + ", ".join(self._expr(e) for e in row) + ("," if len(row) == 1 else "") + ")"
                for row in expr.rows
            )
            return f"ml.ml_cell({rows_s})"

        if isinstance(expr, AnonymousFunc):
            params = ", ".join(
                f"_u{i}" if p == "~" else _safe_ident(p)
                for i, p in enumerate(expr.params)
            )
            return f"(lambda {params}: {self._expr(expr.body)})"

        if isinstance(expr, FuncHandle):
            if expr.target in _OP_FUNC_HANDLES:
                return _OP_FUNC_HANDLES[expr.target]
            if expr.target in _RUNTIME_BUILTINS:
                return f"ml.{expr.target}"
            if expr.target in self._symbol_aliases:
                return self._symbol_aliases[expr.target]
            return _safe_ident(expr.target)

        if isinstance(expr, MetaclassQuery):
            return repr(expr.target)

        if isinstance(expr, FieldAccess):
            dotted = self._dotted_name(expr)
            if dotted and dotted in self._symbol_aliases:
                return self._symbol_aliases[dotted]
            return f"{self._expr(expr.target)}.{_safe_ident(expr.field)}"

        if isinstance(expr, DynamicFieldAccess):
            return f"getattr({self._expr(expr.target)}, str({self._expr(expr.field_expr)}))"

        if isinstance(expr, SuperclassAccess):
            return f"super({_safe_ident(expr.superclass)}, {self._expr(expr.target)})"

        if isinstance(expr, Call):
            callee = self._resolve_callee(expr)
            # Support `varargin{:}` expansion in calls
            args_parts: list[str] = []
            for a in expr.args:
                if (
                    isinstance(a, IndexAccess)
                    and a.is_cell
                    and isinstance(a.target, Identifier)
                    and a.target.name == "varargin"
                    and len(a.indices) == 1
                    and isinstance(a.indices[0], ColonExpr)
                    and a.indices[0].start is None
                ):
                    args_parts.append("*varargin")
                else:
                    args_parts.append(self._expr(a))
            return f"{callee}({', '.join(args_parts)})"

        if isinstance(expr, IndexAccess):
            target_code = self._expr(expr.target)
            if (
                expr.is_cell
                and isinstance(expr.target, Identifier)
                and expr.target.name == "varargin"
            ):
                target_code = "varargin_cell"
            self._end_target_stack.append(target_code)
            try:
                indices_code = ", ".join(self._expr(i) for i in expr.indices)
            finally:
                self._end_target_stack.pop()
            getter = "ml.ml_cell_get" if expr.is_cell else "ml.ml_get"
            return f"{getter}({target_code}, {indices_code})"

        if isinstance(expr, AmbiguousAccess):
            target_code = self._expr(expr.target)
            args_code = ", ".join(self._expr(a) for a in expr.args)
            return f"{target_code}({args_code})"

        msg = f"Unsupported IR expression node: {type(expr).__name__}"
        raise TypeError(msg)


def emit_module(
    module: Module,
    *,
    extra_imports: Sequence[str] = (),
    symbol_aliases: Mapping[str, str] | None = None,
) -> str:
    """Emit Python/NumPy source code for an already-lowered ``Module`` IR."""
    return NumpyBackendVisitor(
        extra_imports=extra_imports,
        symbol_aliases=symbol_aliases,
    ).emit(module)


def translate_source(
    source: str,
    *,
    module_name: str = "<anonymous>",
    symbol_table: MatlabSymbolTable | None = None,
    extra_imports: Sequence[str] = (),
    symbol_aliases: Mapping[str, str] | None = None,
) -> str:
    """Parse, lower, resolve, tag, and emit Python/NumPy code from MATLAB source text."""
    mod = lower_source(source, module_name=module_name, symbol_table=symbol_table)
    return emit_module(mod, extra_imports=extra_imports, symbol_aliases=symbol_aliases)


def translate_file(
    path: Path | str,
    *,
    symbol_table: MatlabSymbolTable | None = None,
    extra_imports: Sequence[str] = (),
    symbol_aliases: Mapping[str, str] | None = None,
) -> str:
    """Parse, lower, resolve, tag, and emit Python/NumPy code from a MATLAB ``.m`` file."""
    mod = lower_file(path, symbol_table=symbol_table)
    return emit_module(mod, extra_imports=extra_imports, symbol_aliases=symbol_aliases)
