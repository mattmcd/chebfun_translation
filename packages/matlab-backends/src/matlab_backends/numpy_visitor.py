"""NumPy/SciPy code-generation visitor lowering ``matlab-ir`` to readable Python."""

from __future__ import annotations

import keyword
import re
from collections.abc import Mapping, Sequence
from pathlib import Path
from typing import Any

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
    {
        "eps",
        "pi",
        "inf",
        "Inf",
        "nan",
        "NaN",
        "true",
        "false",
        "realmax",
        "realmin",
        "flintmax",
    }
)

_ZERO_ARG_CALLABLE_BUILTINS: frozenset[str] = frozenset(
    {
        "drawnow",
        "inputParser",
        "ishold",
        "lastwarn",
        "odeset",
        "rand",
        "randn",
        "rng",
        "tic",
        "toc",
        "warning",
    }
)

_CALLABLE_CONSTANTS: dict[str, str] = {
    "nan": "ml.ml_nan",
    "NaN": "ml.ml_nan",
    "inf": "ml.ml_inf",
    "Inf": "ml.ml_inf",
    "true": "ml.ml_true",
    "false": "ml.ml_false",
    "eps": "ml.ml_eps",
    "realmax": "ml.ml_realmax",
    "realmin": "ml.ml_realmin",
    "flintmax": "ml.ml_flintmax",
}

_RUNTIME_BUILTINS: frozenset[str] = frozenset(
    {
        "abs", "accumarray", "acos", "acosd", "acosh", "acot", "acotd", "acoth", "acsc", "acscd",
        "acsch", "addOptional", "addParamValue", "addParameter", "addRequired", "airy", "all",
        "angle", "any", "arrayfun", "asec", "asecd", "asech", "asin", "asind", "asinh", "assert",
        "assignin", "atan", "atan2", "atand", "atanh", "balance", "besselh", "besseli", "besselj",
        "besselk", "bessely", "beta", "betaln", "blkdiag", "bsxfun", "builtin", "cart2pol",
        "cart2sph", "cat", "ceil",
        "cell", "cell2mat", "cellfun", "char", "chebcoeffs", "chol", "circshift", "complex",
        "compose", "cond", "conj", "contourc", "conv", "cos", "cosd", "cosh", "cot", "cotd",
        "coth", "cross", "csc", "cscd", "csch", "cumprod", "cumsum", "dct", "deal", "deconv",
        "det", "deval", "diag", "diff", "disp", "dlyap", "dot", "double", "eig", "eigs",
        "ellipj", "ellipke", "eps", "erf", "erfc", "erfcinv", "erfcx", "erfinv", "error", "eval",
        "exist", "exp", "expm", "expm1", "eye", "factorial", "feval", "fft", "fft2", "fftn",
        "fftshift",
        "fieldnames", "filter", "find", "fix", "flip", "fliplr", "flipud", "floor", "fminbnd",
        "fminsearch", "fprintf", "full", "func2str", "functions", "fzero", "gamma", "gammaln",
        "get", "getfield", "gmres", "hankel", "hess", "hypot", "idct", "ifft", "ifft2", "ifftn",
        "ifftshift", "imag", "ind2sub", "inline", "inputParser", "int16", "int2str", "int32",
        "int64", "int8", "integral", "integral2", "interp1", "interp2", "interp3", "intersect",
        "intmax", "intmin", "inv", "ipermute", "isa", "iscell", "iscellstr", "ischar", "isclass",
        "iscolumn", "isempty", "isequal", "isequaln", "isfield", "isfinite", "isfloat", "ishold",
        "isinf", "isinteger", "islogical", "ismatrix", "ismember", "ismethod", "isnan",
        "isnumeric", "isobject", "isprop", "isreal", "isrow", "isscalar", "issparse", "isstring",
        "isstruct", "isvector", "kron", "lastwarn", "legendre", "length", "linsolve", "linspace",
        "log",
        "log10", "log1p", "log2", "logical", "logspace", "lower", "lu", "lyap", "mat2cell",
        "max", "mean", "median", "meshgrid", "mfilename", "min", "minandmax", "minres", "mod",
        "nargin", "narginchk", "nargout", "nargoutchk", "nchoosek", "ndgrid", "ndims",
        "nextpow2", "nnz", "nonzeros", "norm", "nthroot", "null", "num2cell", "num2str", "numel",
        "ode113", "ode15s", "ode23", "ode45", "ode78", "ode89", "odeset", "onCleanup", "ones",
        "optimset", "ordqz", "ordschur", "orth", "pagectranspose", "pagemtimes", "pagetranspose",
        "parse", "pascal", "pcg", "permute", "pinv",
        "pol2cart", "polyder", "polyfit", "polyint", "polyval", "pow2", "prod", "psi", "qr",
        "qz", "rand", "randi", "randn", "randperm", "rank", "rats", "rcond", "real", "reallog",
        "realpow", "realsqrt", "regexp", "regexprep", "rem", "repelem", "repmat", "reshape",
        "rethrow", "rmfield", "rng", "roots", "rot90", "round", "rref", "rsf2csf", "schur",
        "sec", "secd", "sech", "set", "setdiff", "setfield", "shiftdim", "sign", "sin", "sind",
        "single", "sinh", "size", "sort", "sortrows", "spalloc", "sparse", "spdiags", "speye",
        "sph2cart", "spones", "sprintf", "sqrt", "squeeze", "std", "str2double", "str2func",
        "str2num",
        "strcat", "strcmp", "strcmpi", "strfind", "string", "strjoin", "strncmp", "strncmpi",
        "strrep", "strsplit", "strtrim", "struct", "sub2ind", "subsasgn", "subsref", "sum",
        "svd", "svds", "sylvester", "symvar", "tan", "tand", "tanh", "tic", "toc", "toeplitz",
        "trace", "tril", "triu", "uint16", "uint32", "uint64", "uint8", "union", "unique",
        "unwrap", "upper", "validateattributes", "var", "vecnorm", "vectorize", "ver",
        "verLessThan",
        "warning", "xor", "zeros",
    }
)

_BUILTIN_CALL_OVERRIDES: dict[str, str] = {
    "class": "ml.class_",
    "and": "ml.ml_and",
    "or": "ml.ml_or",
    "not": "ml.ml_not",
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
    "transpose": "ml.ml_transpose",
    "ctranspose": "ml.ml_ctranspose",
    "horzcat": "ml.ml_horzcat",
    "vertcat": "ml.ml_vertcat",
}

_OP_FUNC_HANDLES: dict[str, str] = {
    "class": "ml.class_",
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
    """Escape Python keywords and reserved runtime/builtin aliases."""
    if keyword.iskeyword(name) or name in (
        "ml",
        "_UNSET",
        "_PERSIST",
        "str",
        "len",
        "getattr",
        "setattr",
        "super",
        "object",
        "isinstance",
        "list",
        "tuple",
    ):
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
        if base.isdigit() and len(base) > 1 and base.startswith("0"):
            base = str(int(base))
        return f"{base}j"
    cleaned = raw.replace("d", "e").replace("D", "e")
    if cleaned.endswith("."):
        cleaned += "0"
    if cleaned.startswith("."):
        cleaned = "0" + cleaned
    if cleaned.isdigit() and len(cleaned) > 1 and cleaned.startswith("0"):
        cleaned = str(int(cleaned))
    return cleaned


def _normalize_matlab_anon_src(raw: str) -> str:
    """Compact whitespace in a MATLAB anonymous function string to match ``func2str``."""
    # Join MATLAB '...' line continuations and newlines
    text = re.sub(r"\.\.\.[^\n]*\n?", " ", raw).strip()
    text = re.sub(r"\s+", " ", text)
    # Strip spaces around MATLAB operators/delimiters outside single/double quotes
    out: list[str] = []
    in_sq = False
    in_dq = False
    no_space_chars = set("()[]{},;+-*/\\^.@=<>&|~:!")
    i = 0
    n = len(text)
    while i < n:
        ch = text[i]
        if ch == "'" and not in_dq:
            # Distinguish transpose vs string literal heuristically: toggle if preceded by space/op
            if in_sq:
                in_sq = False
            elif not out or out[-1] in " ([,{;+-*/\\^=@=<>&|~:":
                in_sq = True
            out.append(ch)
            i += 1
            continue
        if ch == '"' and not in_sq:
            in_dq = not in_dq
            out.append(ch)
            i += 1
            continue
        if ch == " " and not in_sq and not in_dq:
            prev_ch = out[-1] if out else ""
            next_ch = text[i + 1] if i + 1 < n else ""
            if prev_ch in no_space_chars or next_ch in no_space_chars:
                i += 1
                continue
        out.append(ch)
        i += 1
    return "".join(out)


def _format_matlab_expr(expr: Expr) -> str:
    """Fallback IR-to-MATLAB serializer for ``AnonymousFunc`` when source lines are unavailable."""
    if isinstance(expr, Identifier):
        return expr.name
    if isinstance(expr, NumberLiteral):
        return expr.raw
    if isinstance(expr, CharLiteral):
        return "'" + expr.value.replace("'", "''") + "'"
    if isinstance(expr, StringLiteral):
        return '"' + expr.value.replace('"', '""') + '"'
    if isinstance(expr, IgnoredOutput):
        return "~"
    if isinstance(expr, EndIndex):
        return "end"
    if isinstance(expr, ColonExpr):
        if expr.start is None and expr.stop is None:
            return ":"
        assert expr.start is not None and expr.stop is not None
        if expr.step is None:
            return f"{_format_matlab_expr(expr.start)}:{_format_matlab_expr(expr.stop)}"
        return (
            f"{_format_matlab_expr(expr.start)}:"
            f"{_format_matlab_expr(expr.step)}:"
            f"{_format_matlab_expr(expr.stop)}"
        )
    if isinstance(expr, UnaryOp):
        op_s = _format_matlab_expr(expr.operand)
        if expr.op in ("'", ".'"):
            if isinstance(expr.operand, BinaryOp):
                return f"({op_s}){expr.op}"
            return f"{op_s}{expr.op}"
        if isinstance(expr.operand, BinaryOp):
            return f"{expr.op}({op_s})"
        return f"{expr.op}{op_s}"
    if isinstance(expr, BinaryOp):
        prec = {
            "||": 1,
            "&&": 2,
            "|": 3,
            "&": 4,
            "==": 5,
            "~=": 5,
            "<": 5,
            "<=": 5,
            ">": 5,
            ">=": 5,
            "+": 6,
            "-": 6,
            "*": 7,
            ".*": 7,
            "/": 7,
            "./": 7,
            "\\": 7,
            ".\\": 7,
            "^": 8,
            ".^": 8,
        }
        p = prec.get(expr.op, 6)
        lhs = _format_matlab_expr(expr.left)
        rhs = _format_matlab_expr(expr.right)
        if isinstance(expr.left, BinaryOp) and prec.get(expr.left.op, 6) < p:
            lhs = f"({lhs})"
        if isinstance(expr.right, BinaryOp) and prec.get(expr.right.op, 6) <= p:
            rhs = f"({rhs})"
        return f"{lhs}{expr.op}{rhs}"
    if isinstance(expr, MatrixLiteral):
        rows = [",".join(_format_matlab_expr(e) for e in row) for row in expr.rows]
        return "[" + ";".join(rows) + "]"
    if isinstance(expr, CellLiteral):
        rows = [",".join(_format_matlab_expr(e) for e in row) for row in expr.rows]
        return "{" + ";".join(rows) + "}"
    if isinstance(expr, FieldAccess):
        return f"{_format_matlab_expr(expr.target)}.{expr.field}"
    if isinstance(expr, DynamicFieldAccess):
        return f"{_format_matlab_expr(expr.target)}.({_format_matlab_expr(expr.field_expr)})"
    if isinstance(expr, FuncHandle):
        return f"@{expr.target}"
    if isinstance(expr, AnonymousFunc):
        return f"@({','.join(expr.params)}){_format_matlab_expr(expr.body)}"
    if isinstance(expr, Call):
        args_s = ",".join(_format_matlab_expr(a) for a in expr.args)
        return f"{_format_matlab_expr(expr.target)}({args_s})"
    if isinstance(expr, IndexAccess):
        idx_s = ",".join(_format_matlab_expr(i) for i in expr.indices)
        lbr, rbr = ("{", "}") if expr.is_cell else ("(", ")")
        return f"{_format_matlab_expr(expr.target)}{lbr}{idx_s}{rbr}"
    if isinstance(expr, AmbiguousAccess):
        args_s = ",".join(_format_matlab_expr(a) for a in expr.args)
        return f"{_format_matlab_expr(expr.target)}({args_s})"
    return ""


def _is_attr_true(attributes: Sequence[Any], attr_name: str) -> bool:
    """Return True if MATLAB class/property/method *attributes* enable *attr_name*."""
    return any(
        a.name == attr_name
        and not a.negated
        and (
            a.value is None
            or (isinstance(a.value, Identifier) and a.value.name.lower() == "true")
            or (isinstance(a.value, NumberLiteral) and a.value.raw == "1")
        )
        for a in attributes
    )


class NumpyBackendVisitor:
    """Emit readable, executable Python/NumPy source code from a ``matlab-ir`` ``Module``."""

    def __init__(
        self,
        *,
        extra_imports: Sequence[str] = (),
        symbol_aliases: Mapping[str, str] | None = None,
        enclosing_class: str | None = None,
        private_aliases: Mapping[str, str] | None = None,
        class_names: frozenset[str] = frozenset(),
        class_method_names: frozenset[str] = frozenset(),
        external_func_names: frozenset[str] = frozenset(),
        class_aliases: Mapping[str, str] | None = None,
        source_text: str | None = None,
    ) -> None:
        self._extra_imports = tuple(extra_imports)
        self._symbol_aliases: dict[str, str] = dict(symbol_aliases or {})
        self._enclosing_class: str | None = enclosing_class
        self._private_aliases: dict[str, str] = dict(private_aliases or {})
        self._class_names: frozenset[str] = class_names
        self._class_method_names: frozenset[str] = class_method_names
        self._external_func_names: frozenset[str] = external_func_names
        self._class_aliases: dict[str, str] = dict(class_aliases or {})
        self._source_text: str | None = source_text
        self._source_lines: list[str] | None = None
        self._lines: list[str] = []
        self._indent: int = 0
        self._local_vars_stack: list[set[str]] = [set()]
        self._out_args_stack: list[tuple[str, ...]] = []
        self._uses_nargout_var_stack: list[bool] = []
        self._end_target_stack: list[str] = []
        self._persist_vars_stack: list[dict[str, str]] = [{}]
        self._func_name_stack: list[str] = []
        self._local_funcs: set[str] = set()
        self._nested_funcs: set[str] = set()
        self._primary_func_name: str | None = None
        self._current_method_name: str | None = None

    def emit(self, module: Module) -> str:
        """Lower *module* to a complete Python source module string."""
        self._lines = []
        self._indent = 0
        self._local_funcs = {fn.name for fn in module.functions}
        self._primary_func_name = (
            module.functions[0].name if (module.functions and not module.classes) else None
        )
        if self._source_text is not None:
            self._source_lines = self._source_text.splitlines()
        elif module.source_path:
            sp = Path(module.source_path)
            if sp.is_file():
                try:
                    raw_src = sp.read_text(encoding="utf-8", errors="replace")
                    self._source_lines = raw_src.splitlines()
                except OSError:
                    self._source_lines = None
            else:
                self._source_lines = None
        else:
            self._source_lines = None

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
        self._emit("_PERSIST: dict[str, Any] = {}")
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
        _builtin_bases = {
            "double",
            "single",
            "logical",
            "char",
            "int8",
            "int16",
            "int32",
            "int64",
            "uint8",
            "uint16",
            "uint32",
            "uint64",
        }
        raw_bases: list[str] = []
        for b in cls.superclasses:
            if b == "handle":
                raw_bases.append("ml.MatlabHandleObject")
            elif b in _builtin_bases:
                raw_bases.append("ml.MatlabObject")
            else:
                raw_bases.append(_safe_ident(b))
        bases = ", ".join(raw_bases) or "ml.MatlabObject"
        self._emit(f"class {_safe_ident(cls.name)}({bases}):")
        self._indent += 1

        stored_props = [
            p
            for pb in cls.property_blocks
            if not _is_attr_true(pb.attributes, "Dependent")
            for p in pb.properties
        ]
        dependent_props = {
            p.name
            for pb in cls.property_blocks
            if _is_attr_true(pb.attributes, "Dependent")
            for p in pb.properties
        }
        self._emit("@classmethod")
        self._emit("def _init_default_props(cls, obj: Any) -> None:")
        self._indent += 1
        self._emit("super()._init_default_props(obj)")
        for prop in stored_props:
            default_expr = (
                self._expr(prop.default) if prop.default is not None else "ml.ml_empty()"
            )
            self._emit(f"obj.{_safe_ident(prop.name)} = {default_expr}")
        self._indent -= 1
        self._emit("")

        ctor_fn: FunctionDef | None = None
        for mb in cls.method_blocks:
            for fn in mb.functions:
                if fn.name == cls.name:
                    ctor_fn = fn
                    break

        if ctor_fn is not None:
            self._emit("def __new__(cls, *args: Any, **kwargs: Any) -> Any:")
            self._indent += 1
            safe_cls = _safe_ident(cls.name)
            self._emit("_arg0_cls = ml.ml_object_class(args[0]) if args else None")
            self._emit(
                f"if _arg0_cls is not None and not issubclass(_arg0_cls, cls) "
                f"and hasattr(_arg0_cls, {safe_cls!r}):"
            )
            self._indent += 1
            self._emit(f"return getattr(_arg0_cls, {_safe_ident(cls.name)!r})(*args)")
            self._indent -= 1
            self._emit("obj = object.__new__(cls)")
            self._emit("cls._init_default_props(obj)")
            self._emit("return cls._matlab_ctor(obj, *args, **kwargs)")
            self._indent -= 1
            self._emit("")
            self._emit_constructor(ctor_fn)
            self._emit("")
        else:
            self._emit("def __new__(cls, *args: Any, **kwargs: Any) -> Any:")
            self._indent += 1
            self._emit("obj = object.__new__(cls)")
            self._emit("cls._init_default_props(obj)")
            self._emit("return obj")
            self._indent -= 1
            self._emit("")

        prev_cls = self._enclosing_class
        self._enclosing_class = cls.name
        prop_getters: dict[str, str] = {}
        prop_setters: dict[str, str] = {}
        try:
            for mb in cls.method_blocks:
                is_static = _is_attr_true(mb.attributes, "Static")
                for fn in mb.functions:
                    if fn.name == cls.name:
                        continue
                    if fn.name.startswith("get."):
                        prop_getters[fn.name[4:]] = _safe_ident(fn.name.replace(".", "_"))
                    elif fn.name.startswith("set."):
                        prop_setters[fn.name[4:]] = _safe_ident(fn.name.replace(".", "_"))
                    if is_static:
                        self._emit("@staticmethod")
                    self._emit_function(fn, is_method=not is_static)
                    self._emit("")
            # Wire Python @property descriptors for Dependent properties (and any get.<p>
            # without a stored field) so both Python `obj.prop` and `ml.ml_getfield` work.
            stored_names = {p.name for p in stored_props}
            for pname in sorted(dependent_props | (set(prop_getters) - stored_names)):
                gname = prop_getters.get(pname)
                sname = prop_setters.get(pname)
                safe_p = _safe_ident(pname)
                if gname and sname:
                    self._emit(f"def _prop_set_{safe_p}(self: Any, val: Any) -> None:")
                    self._indent += 1
                    self._emit(f"self.{sname}(val)")
                    self._indent -= 1
                    self._emit(f"{safe_p} = property({gname}, _prop_set_{safe_p})")
                elif gname:
                    self._emit(f"{safe_p} = property({gname})")
                elif sname:
                    self._emit(f"def _prop_set_{safe_p}(self: Any, val: Any) -> None:")
                    self._indent += 1
                    self._emit(f"self.{sname}(val)")
                    self._indent -= 1
                    self._emit(f"{safe_p} = property(None, _prop_set_{safe_p})")
        finally:
            self._enclosing_class = prev_cls

        self._indent -= 1

    def _emit_constructor(self, fn: FunctionDef) -> None:
        """Emit a MATLAB class constructor as ``_matlab_ctor(obj, ...)`` returning ``obj``."""
        obj_name = _safe_ident(fn.out_args[0]) if fn.out_args and fn.out_args[0] != "~" else "obj"
        params_code: list[str] = [f"{obj_name}: Any"]
        positional_names: list[str] = []
        has_varargin = False
        unused_idx = 0

        for p in fn.in_args:
            if p == "varargin":
                params_code.append("*_varargin: Any")
                has_varargin = True
            elif p == "~":
                uname = f"_unused_{unused_idx}"
                unused_idx += 1
                params_code.append(f"{uname}: Any = _UNSET")
                positional_names.append(uname)
            else:
                sname = _safe_ident(p)
                params_code.append(f"{sname}: Any = _UNSET")
                positional_names.append(sname)

        self._emit("@staticmethod")
        self._emit(f"def _matlab_ctor({', '.join(params_code)}) -> Any:")
        self._indent += 1

        scope_vars = {p for p in fn.in_args if p != "~"} | {obj_name}
        self._local_vars_stack.append(scope_vars)
        self._out_args_stack.append((obj_name,))
        self._uses_nargout_var_stack.append(False)
        self._persist_vars_stack.append({})
        self._func_name_stack.append(fn.name)

        if fn.uses_nargin:
            pos_tuple = ", ".join(positional_names)
            if len(positional_names) == 1:
                pos_tuple += ","
            base_expr = (
                f"len([_a for _a in ({pos_tuple}) if _a is not _UNSET])"
                if positional_names
                else "0"
            )
            if has_varargin:
                self._emit(f"_nargin = {base_expr} + len(_varargin)")
            else:
                self._emit(f"_nargin = {base_expr}")

        if has_varargin:
            self._emit("varargin = [list(_varargin)] if _varargin else []")

        # Pre-initialize local variables mutated via field/index/cell access so
        # loop-accumulated or conditionally-populated containers are never wiped per iteration.
        exist_var_names = self._collect_exist_var_names(fn.body)
        mutated_containers = self._collect_mutated_container_vars(fn.body)
        for cname in sorted(mutated_containers - scope_vars - exist_var_names):
            self._emit(f"{_safe_ident(cname)} = ml.ml_empty()")
            self._local_vars.add(cname)

        if fn.nested_functions:
            outer_assigned = frozenset(
                self._collect_assigned_vars(fn.body)
                | {p for p in fn.in_args if p != "~"}
                | {o for o in fn.out_args if o != "~"}
            )
            for nf in fn.nested_functions:
                self._emit_function(nf, enclosing_vars=outer_assigned)
                self._emit("")

        for stmt in fn.body:
            self._emit_stmt(stmt)

        self._emit_return_line()
        self._func_name_stack.pop()
        self._persist_vars_stack.pop()
        self._uses_nargout_var_stack.pop()
        self._out_args_stack.pop()
        self._local_vars_stack.pop()
        self._indent -= 1

    def _emit_function(
        self,
        fn: FunctionDef,
        *,
        is_method: bool = False,
        enclosing_vars: frozenset[str] = frozenset(),
    ) -> None:
        fn_name = _safe_ident(fn.name.replace(".", "_"))
        params_code: list[str] = []
        positional_names: list[str] = []
        has_varargin = False
        unused_idx = 0

        for idx, p in enumerate(fn.in_args):
            if p == "varargin":
                params_code.append("*_varargin: Any")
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

        own_params = {p for p in fn.in_args if p != "~"} | {o for o in fn.out_args if o != "~"}
        if enclosing_vars:
            nested_written = self._collect_assigned_vars(fn.body)
            nonlocals = sorted((nested_written & enclosing_vars) - own_params)
            if nonlocals:
                nl_names = ", ".join(_safe_ident(v) for v in nonlocals)
                self._emit(f"nonlocal {nl_names}")
        scope_vars = set(own_params) | set(enclosing_vars)
        needs_nargout_iso = fn.uses_nargout or len(fn.out_args) > 1 or fn.uses_varargout
        self._local_vars_stack.append(scope_vars)
        self._out_args_stack.append(fn.out_args)
        self._uses_nargout_var_stack.append(needs_nargout_iso)
        self._persist_vars_stack.append({})
        self._func_name_stack.append(fn_name)

        if needs_nargout_iso:
            self._emit("_nargout = ml.nargout()")
            self._emit("with ml.nargout_context(1):")
            self._indent += 1

        # Compute _nargin (avoid `sum(...)` which collides with MATLAB `function ... = sum(...)`)
        if fn.uses_nargin:
            pos_tuple = ", ".join(positional_names)
            if len(positional_names) == 1:
                pos_tuple += ","
            base_expr = (
                f"len([_a for _a in ({pos_tuple}) if _a is not _UNSET])"
                if positional_names
                else "0"
            )
            if has_varargin:
                self._emit(f"_nargin = {base_expr} + len(_varargin)")
            else:
                self._emit(f"_nargin = {base_expr}")

        # Convert varargin tuple to 1-based MATLAB cell if referenced
        if has_varargin:
            self._emit("varargin = [list(_varargin)] if _varargin else []")

        # Copy-on-Write guards from Phase 3 Semantics Tagging Pass
        for mp in fn.mutated_params:
            smp = _safe_ident(mp)
            self._emit(f"if {smp} is not _UNSET:")
            self._indent += 1
            self._emit(f"{smp} = ml.ml_copy({smp})")
            self._indent -= 1

        # Pre-initialize outputs not already in input parameters.
        # If the function checks `exist('out', 'var')`, initialize to `_UNSET` instead of `[]`.
        exist_var_names = self._collect_exist_var_names(fn.body)
        in_set = set(fn.in_args)
        initialized_vars: set[str] = set(in_set) | set(enclosing_vars)
        for out_name in fn.out_args:
            if out_name == "varargout":
                self._emit("varargout = ml.ml_cell()")
                initialized_vars.add("varargout")
            elif out_name != "~" and out_name not in in_set:
                if out_name in exist_var_names:
                    self._emit(f"{_safe_ident(out_name)} = _UNSET")
                else:
                    self._emit(f"{_safe_ident(out_name)} = ml.ml_empty()")
                initialized_vars.add(out_name)

        # Pre-initialize local variables mutated via field/index access (e.g. `data.domain = ...`)
        # so conditional branches can never trigger Python UnboundLocalError.
        mutated_containers = self._collect_mutated_container_vars(fn.body)
        for cname in sorted(mutated_containers - initialized_vars - exist_var_names):
            self._emit(f"{_safe_ident(cname)} = ml.ml_empty()")
            self._local_vars.add(cname)

        # Nested functions (share enclosing function workspace)
        prev_nested = set(self._nested_funcs)
        if fn.nested_functions:
            self._nested_funcs |= {nf.name for nf in fn.nested_functions}
            outer_assigned = frozenset(
                self._collect_assigned_vars(fn.body) | own_params | enclosing_vars
            )
            for nf in fn.nested_functions:
                self._emit_function(nf, enclosing_vars=outer_assigned)
                self._emit("")

        prev_method = self._current_method_name
        if is_method:
            self._current_method_name = fn.name
        elif self._enclosing_class and fn.name == self._primary_func_name and not enclosing_vars:
            self._current_method_name = fn.name
        try:
            for stmt in fn.body:
                self._emit_stmt(stmt)

            # Implicit return at end of function
            self._emit_return_line()
        finally:
            self._current_method_name = prev_method
            self._nested_funcs = prev_nested

        if needs_nargout_iso:
            self._indent -= 1

        self._func_name_stack.pop()
        self._persist_vars_stack.pop()
        self._uses_nargout_var_stack.pop()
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
        use_local_nout = bool(self._uses_nargout_var_stack and self._uses_nargout_var_stack[-1])
        if len(out_args) == 1 and out_args[0] == "varargout":
            if use_local_nout:
                self._emit("return ml.ml_unpack_varargout(varargout, _nargout)")
            else:
                self._emit("return ml.ml_unpack_varargout(varargout)")
            return
        rendered = [
            "ml.ml_empty()" if o == "~" else _safe_ident(o)
            for o in out_args
        ]
        if len(rendered) == 1:
            self._emit(f"return {rendered[0]}")
        elif use_local_nout:
            self._emit(f"return ml.ml_return_n(_nargout, {', '.join(rendered)})")
        else:
            self._emit(f"return ml.ml_return({', '.join(rendered)})")

    # ------------------------------------------------------------------
    # Statements
    # ------------------------------------------------------------------

    def _emit_stmt(self, stmt: Stmt) -> None:
        if isinstance(stmt, Assign):
            self._emit_assign(stmt)
        elif isinstance(stmt, ExprStmt):
            eval_assign = self._match_eval_var_assign(stmt.expr)
            if eval_assign is not None:
                lhs_name, call_code = eval_assign
                self._local_vars.add(lhs_name)
                self._emit(f"{_safe_ident(lhs_name)} = {call_code}")
            else:
                self._emit(self._expr(stmt.expr))
        elif isinstance(stmt, IfStmt):
            pre_vars = set(self._local_vars)
            union_vars = set(pre_vars)
            self._emit(f"if ml.ml_bool({self._expr(stmt.condition)}):")
            self._emit_block(stmt.then_body)
            union_vars |= self._local_vars
            for br in stmt.elseif_branches:
                self._local_vars_stack[-1] = set(pre_vars)
                self._emit(f"elif ml.ml_bool({self._expr(br.condition)}):")
                self._emit_block(br.body)
                union_vars |= self._local_vars
            if stmt.else_body:
                self._local_vars_stack[-1] = set(pre_vars)
                self._emit("else:")
                self._emit_block(stmt.else_body)
                union_vars |= self._local_vars
            self._local_vars_stack[-1] = union_vars
        elif isinstance(stmt, SwitchStmt):
            pre_vars = set(self._local_vars)
            union_vars = set(pre_vars)
            self._emit(f"_switch_val = {self._expr(stmt.expr)}")
            for i, case in enumerate(stmt.cases):
                self._local_vars_stack[-1] = set(pre_vars)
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
                        f"{kw} ml.ml_switch_match(_switch_val, {self._expr(case.expr)}):"
                    )
                self._emit_block(case.body)
                union_vars |= self._local_vars
            if stmt.otherwise_body:
                self._local_vars_stack[-1] = set(pre_vars)
                self._emit("else:")
                self._emit_block(stmt.otherwise_body)
                union_vars |= self._local_vars
            self._local_vars_stack[-1] = union_vars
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
            if stmt.catch_var:
                catch_name = _safe_ident(stmt.catch_var)
                self._local_vars.add(stmt.catch_var)
                self._emit("except Exception as _raw_exc:")
                self._indent += 1
                self._emit(f"{catch_name} = ml.ml_wrap_exception(_raw_exc)")
                if not stmt.catch_body:
                    self._emit("pass")
                else:
                    for c_stmt in stmt.catch_body:
                        self._emit_stmt(c_stmt)
                self._indent -= 1
            else:
                self._emit("except Exception:")
                self._emit_block(stmt.catch_body)
        elif isinstance(stmt, SpmdStmt):
            self._emit_block(stmt.body)
        elif isinstance(stmt, GlobalStmt):
            names = ", ".join(_safe_ident(n) for n in stmt.names)
            self._local_vars.update(stmt.names)
            self._emit(f"global {names}")
        elif isinstance(stmt, PersistentStmt):
            self._local_vars.update(stmt.names)
            prefix = ".".join(self._func_name_stack) if self._func_name_stack else "_mod"
            for pname in stmt.names:
                key = f"{prefix}:{pname}"
                self._persist_vars_stack[-1][pname] = key
                self._emit(f"{_safe_ident(pname)} = _PERSIST.get({key!r}, ml.ml_empty())")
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
        before = len(self._lines)
        for stmt in stmts:
            self._emit_stmt(stmt)
        has_code = any(
            line.strip() and not line.lstrip().startswith("#") for line in self._lines[before:]
        )
        if not has_code:
            self._emit("pass")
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
        # Handle `[varargout{1:nargout}] = f(...)` and `[c{1:k}] = f(...)` multi-output cell capture
        if (
            isinstance(target, IndexAccess)
            and target.is_cell
            and len(target.indices) == 1
            and isinstance(target.indices[0], ColonExpr)
            and target.indices[0].start is not None
            and isinstance(stmt.value, (Call, IndexAccess))
        ):
            idx_expr = self._expr(target.indices[0])
            self._emit(f"_cell_idx = {idx_expr}")
            rhs = self._expr_with_nargout(stmt.value, "ml.ml_nargout_count(_cell_idx)")
            if isinstance(target.target, Identifier):
                base = self._expr(target.target)
                if target.target.name not in self._local_vars:
                    self._local_vars.add(target.target.name)
                    self._emit(f"{base} = ml.ml_cell()")
                self._emit(f"{base} = ml.ml_cell_set({base}, {rhs}, _cell_idx)")
            else:
                self._emit_single_assign(target, rhs)
            return

        rhs = self._expr(stmt.value)
        if isinstance(target, IgnoredOutput):
            self._emit(f"_ = {rhs}")
            return
        self._emit_single_assign(target, rhs)

    def _emit_single_assign(self, target: Expr, rhs_code: str) -> None:
        if isinstance(target, Identifier):
            self._local_vars.add(target.name)
            safe_t = "_nargin" if target.name == "nargin" else _safe_ident(target.name)
            self._emit(f"{safe_t} = {rhs_code}")
            if target.name in self._persist_vars_stack[-1]:
                pkey = self._persist_vars_stack[-1][target.name]
                self._emit(f"_PERSIST[{pkey!r}] = {safe_t}")
            return

        if isinstance(target, FieldAccess):
            field_lit = repr(_safe_ident(target.field))
            if isinstance(target.target, Identifier):
                base = self._expr(target.target)
                if target.target.name not in self._local_vars:
                    self._local_vars.add(target.target.name)
                    self._emit(f"{base} = ml.MatlabStruct()")
                    self._emit(f"{base}.{_safe_ident(target.field)} = {rhs_code}")
                else:
                    self._emit(f"{base} = ml.ml_setfield({base}, {field_lit}, {rhs_code})")
            elif isinstance(target.target, FieldAccess):
                inner_val = (
                    f"ml.ml_getfield_or_empty({self._expr(target.target.target)}, "
                    f"{_safe_ident(target.target.field)!r})"
                )
                self._emit(f"_nested_tmp = ml.ml_setfield({inner_val}, {field_lit}, {rhs_code})")
                self._emit_single_assign(target.target, "_nested_tmp")
            elif isinstance(target.target, IndexAccess):
                inner_val = self._expr(target.target)
                self._emit(f"_nested_tmp = ml.ml_setfield({inner_val}, {field_lit}, {rhs_code})")
                self._emit_single_assign(target.target, "_nested_tmp")
            else:
                base = self._expr(target.target)
                self._emit(f"{base}.{_safe_ident(target.field)} = {rhs_code}")
            return

        if isinstance(target, DynamicFieldAccess):
            base = self._expr(target.target)
            field_expr = self._expr(target.field_expr)
            self._emit(f"setattr({base}, str({field_expr}), {rhs_code})")
            return

        if isinstance(target, IndexAccess):
            setter = "ml.ml_cell_set" if target.is_cell else "ml.ml_set_cow"
            if isinstance(target.target, Identifier):
                base = self._expr(target.target)
                if target.target.name not in self._local_vars:
                    self._local_vars.add(target.target.name)
                    init_rhs = "ml.ml_cell()" if target.is_cell else "ml.ml_empty()"
                    self._emit(f"{base} = {init_rhs}")
                self._end_target_stack.append(base)
                try:
                    idx_code = ", ".join(self._expr(i) for i in target.indices)
                finally:
                    self._end_target_stack.pop()
                self._emit(f"{base} = {setter}({base}, {rhs_code}, {idx_code})")
                if target.target.name in self._persist_vars_stack[-1]:
                    pkey = self._persist_vars_stack[-1][target.target.name]
                    self._emit(f"_PERSIST[{pkey!r}] = {base}")
            elif isinstance(target.target, (IndexAccess, FieldAccess)):
                if isinstance(target.target, FieldAccess):
                    inner_val = (
                        f"ml.ml_getfield_or_empty({self._expr(target.target.target)}, "
                        f"{_safe_ident(target.target.field)!r})"
                    )
                else:
                    inner_val = self._expr(target.target)
                self._end_target_stack.append(inner_val)
                try:
                    idx_code = ", ".join(self._expr(i) for i in target.indices)
                finally:
                    self._end_target_stack.pop()
                self._emit(f"_nested_tmp = {setter}({inner_val}, {rhs_code}, {idx_code})")
                self._emit_single_assign(target.target, "_nested_tmp")
            else:
                base = self._emit_index_target(target.target)
                self._end_target_stack.append(base)
                try:
                    idx_code = ", ".join(self._expr(i) for i in target.indices)
                finally:
                    self._end_target_stack.pop()
                self._emit(f"{base} = {setter}({base}, {rhs_code}, {idx_code})")
            return

        self._emit(f"{self._expr(target)} = {rhs_code}")

    # ------------------------------------------------------------------
    # Expressions
    # ------------------------------------------------------------------

    def _match_eval_var_assign(self, expr: Expr) -> tuple[str, str] | None:
        """Detect ``eval(['var = ' ...])`` so MATLAB local rebinding works in Python."""
        if (
            not isinstance(expr, Call)
            or not isinstance(expr.target, Identifier)
            or expr.target.name != "eval"
            or len(expr.args) != 1
        ):
            return None
        arg = expr.args[0]
        if (
            isinstance(arg, MatrixLiteral)
            and len(arg.rows) == 1
            and arg.rows[0]
            and isinstance(arg.rows[0][0], (CharLiteral, StringLiteral))
        ):
            m = re.match(r"^\s*([A-Za-z_]\w*)(?:\.[A-Za-z_]\w*)?\s*=\s*$", arg.rows[0][0].value)
            if m:
                return m.group(1), self._expr(expr)
        return None

    def _format_call_args(self, args: tuple[Expr, ...]) -> list[str]:
        args_parts: list[str] = []
        for a in args:
            if (
                isinstance(a, IndexAccess)
                and a.is_cell
                and len(a.indices) == 1
                and isinstance(a.indices[0], ColonExpr)
                and a.indices[0].start is None
            ):
                if isinstance(a.target, Identifier) and a.target.name == "varargin":
                    args_parts.append("*(varargin[0] if varargin else ())")
                else:
                    args_parts.append(f"*ml.ml_cell_expand({self._expr(a.target)})")
            elif (
                isinstance(a, IndexAccess)
                and a.is_cell
                and any(isinstance(idx, ColonExpr) for idx in a.indices)
            ):
                args_parts.append(f"*ml.ml_as_csl({self._expr(a)})")
            else:
                args_parts.append(self._expr(a))
        return args_parts

    def _emit_call_expr(self, call: Call, *, n_out: int | str | None = None) -> str:
        target = call.target

        # Local variable call `v(args...)`: in MATLAB a local variable may hold a
        # function handle, a MatlabObject, or a numeric array (even reassigned from
        # one to the other within the same function). Routing through `ml.ml_get`
        # handles all three and preserves `end` target tracking.
        if (
            isinstance(target, Identifier)
            and target.name in self._local_vars
            and target.name not in self._local_funcs
            and target.name not in self._nested_funcs
            and call.args
        ):
            target_code = _safe_ident(target.name)
            self._end_target_stack.append(target_code)
            try:
                lv_args = self._format_call_args(call.args)
            finally:
                self._end_target_stack.pop()
            joined_lv = ", ".join([target_code, *lv_args])
            if n_out is not None:
                return f"ml.ml_call_nargout({n_out}, ml.ml_get, {joined_lv})"
            return f"ml.ml_get({joined_lv})"

        args_parts = self._format_call_args(call.args)

        # Superclass method or constructor call: `method@Super(obj, ...)` or `obj@Super(...)`
        if isinstance(target, SuperclassAccess):
            _builtin_bases = {
                "double", "single", "logical", "char",
                "int8", "int16", "int32", "int64", "uint8", "uint16", "uint32", "uint64",
            }
            super_cls = _safe_ident(target.superclass)
            if isinstance(target.target, Identifier):
                tname = target.target.name
                if target.superclass in _builtin_bases:
                    if tname in self._local_vars:
                        callee = f"ml.{target.superclass}"
                        call_args = args_parts
                    else:
                        callee = f"ml.{_safe_ident(tname)}"
                        call_args = args_parts
                elif tname in self._local_vars:
                    callee = f"{super_cls}._matlab_ctor"
                    call_args = [self._expr(target.target), *args_parts]
                else:
                    callee = f"{super_cls}.{_safe_ident(tname)}"
                    call_args = args_parts
                joined = ", ".join(call_args)
                if n_out is not None:
                    return (
                        f"ml.ml_call_nargout({n_out}, {callee}, {joined})"
                        if joined
                        else f"ml.ml_call_nargout({n_out}, {callee})"
                    )
                return f"{callee}({joined})"

        # Inside `@ClassName/method.m` (or its local helpers) or inline classdef method,
        # calling `method(child)` dispatches dynamically to the runtime type of `child`.
        if (
            self._enclosing_class
            and isinstance(target, Identifier)
            and target.name in {self._current_method_name, self._primary_func_name}
            and target.name not in self._symbol_aliases
            and target.name not in self._class_aliases
            and target.name not in self._local_vars
            and target.name not in _BUILTIN_CALL_OVERRIDES
            and target.name not in _RUNTIME_BUILTINS
        ):
            m_lit = repr(target.name)
            joined_args = ", ".join([m_lit, *args_parts])
            if n_out is not None:
                return f"ml.ml_call_nargout({n_out}, ml.ml_dispatch, {joined_args})"
            return f"ml.ml_dispatch({joined_args})"

        # Bare class_method call inside `@ClassName` or test scripts: dynamic dispatch
        if (
            isinstance(target, Identifier)
            and call.resolution == "class_method"
            and target.name not in self._symbol_aliases
            and target.name not in self._local_funcs
            and target.name not in self._local_vars
            and target.name not in _BUILTIN_CALL_OVERRIDES
            and target.name not in _RUNTIME_BUILTINS
        ):
            m_lit = repr(target.name)
            joined_args = ", ".join([m_lit, *args_parts])
            if n_out is not None:
                return f"ml.ml_call_nargout({n_out}, ml.ml_dispatch, {joined_args})"
            return f"ml.ml_dispatch({joined_args})"

        callee = self._resolve_callee(call)
        joined = ", ".join(args_parts)
        if n_out is not None:
            return (
                f"ml.ml_call_nargout({n_out}, {callee}, {joined})"
                if joined
                else f"ml.ml_call_nargout({n_out}, {callee})"
            )
        return f"{callee}({joined})"

    def _emit_index_target(self, target: Expr) -> str:
        if isinstance(target, Identifier):
            if (
                target.name in (self._class_names | self._external_func_names)
                and target.name not in self._local_vars
            ):
                return _safe_ident(target.name)
        if isinstance(target, FieldAccess):
            dotted = self._dotted_name(target)
            if dotted and dotted in self._symbol_aliases:
                return self._symbol_aliases[dotted]
            if (
                isinstance(target.target, Identifier)
                and target.target.name in self._class_names
                and target.target.name not in self._local_vars
            ):
                cls_ref = self._class_aliases.get(
                    target.target.name, _safe_ident(target.target.name)
                )
                return f"{cls_ref}.{_safe_ident(target.field)}"
            return (
                f"ml.ml_getfield({self._expr(target.target)}, "
                f"{_safe_ident(target.field)!r}, False)"
            )
        return self._expr(target)

    def _expr_with_nargout(self, expr: Expr, n_out: int | str) -> str:
        if isinstance(expr, Call):
            return self._emit_call_expr(expr, n_out=n_out)
        if (
            isinstance(expr, Identifier)
            and expr.name in _ZERO_ARG_CALLABLE_BUILTINS
            and expr.name not in self._local_vars
            and expr.name not in self._local_funcs
            and expr.name not in self._nested_funcs
        ):
            return f"ml.ml_call_nargout({n_out}, ml.{_safe_ident(expr.name)})"
        if isinstance(expr, BinaryOp) and expr.op in _BINARY_OP_MAP:
            return (
                f"ml.ml_call_nargout({n_out}, {_BINARY_OP_MAP[expr.op]}, "
                f"{self._expr(expr.left)}, {self._expr(expr.right)})"
            )
        if isinstance(expr, IndexAccess):
            target_code = self._emit_index_target(expr.target)
            self._end_target_stack.append(target_code)
            try:
                indices_code = ", ".join(self._expr(i) for i in expr.indices)
            finally:
                self._end_target_stack.pop()
            getter = "ml.ml_cell_get" if expr.is_cell else "ml.ml_get"
            if indices_code:
                return f"ml.ml_call_nargout({n_out}, {getter}, {target_code}, {indices_code})"
            return f"ml.ml_call_nargout({n_out}, {getter}, {target_code})"
        return self._expr(expr)

    def _resolve_callee(self, call: Call) -> str:
        target = call.target
        if isinstance(target, Identifier):
            name = target.name
            if name in self._symbol_aliases:
                return self._symbol_aliases[name]
            if name in self._class_aliases and name not in self._local_vars:
                return self._class_aliases[name]
            if call.resolution == "private_function" and name in self._private_aliases:
                return self._private_aliases[name]
            # Inside an overridden builtin method `@Class/size.m`, calling `size(f.coeffs)`
            # must dispatch dynamically through `ml.size` (which also handles recursive
            # calls on MatlabObject instances).
            if self._enclosing_class and name == self._primary_func_name:
                if name in _BUILTIN_CALL_OVERRIDES:
                    return _BUILTIN_CALL_OVERRIDES[name]
                if name in _RUNTIME_BUILTINS:
                    return f"ml.{_safe_ident(name)}"
            if name in self._local_funcs or name in self._local_vars:
                return _safe_ident(name)
            if name in _CALLABLE_CONSTANTS:
                return _CALLABLE_CONSTANTS[name]
            if name in _BUILTIN_CALL_OVERRIDES:
                return _BUILTIN_CALL_OVERRIDES[name]
            if call.resolution == "static_method" and self._enclosing_class:
                return f"{_safe_ident(self._enclosing_class)}.{_safe_ident(name)}"
            if call.resolution == "builtin" or name in _RUNTIME_BUILTINS:
                return f"ml.{_safe_ident(name)}"
            return _safe_ident(name)
        if isinstance(target, FieldAccess):
            dotted = self._dotted_name(target)
            if dotted and dotted in self._symbol_aliases:
                return self._symbol_aliases[dotted]
            if isinstance(target.target, Identifier) and target.target.name in self._class_names:
                cls_ref = self._class_aliases.get(
                    target.target.name, _safe_ident(target.target.name)
                )
                return f"{cls_ref}.{_safe_ident(target.field)}"
            return f"{self._expr(target.target)}.{_safe_ident(target.field)}"
        return self._expr(target)

    @classmethod
    def _collect_mutated_container_vars(cls, stmts: Sequence[Stmt]) -> set[str]:
        """Find variables mutated via ``v.field = ...`` or ``v(i) = ...`` in *stmts*."""
        out: set[str] = set()

        def _root_name(expr: Expr) -> str | None:
            cur: Expr = expr
            while isinstance(cur, (FieldAccess, IndexAccess, DynamicFieldAccess)):
                cur = cur.target
            return cur.name if isinstance(cur, Identifier) else None

        def _walk(body: Sequence[Stmt]) -> None:
            for s in body:
                if isinstance(s, Assign):
                    for t in s.targets:
                        if isinstance(t, (FieldAccess, IndexAccess, DynamicFieldAccess)):
                            rn = _root_name(t)
                            if rn is not None:
                                out.add(rn)
                elif isinstance(s, IfStmt):
                    _walk(s.then_body)
                    for br in s.elseif_branches:
                        _walk(br.body)
                    _walk(s.else_body)
                elif isinstance(s, SwitchStmt):
                    for c in s.cases:
                        _walk(c.body)
                    _walk(s.otherwise_body)
                elif isinstance(s, ForLoop):
                    _walk(s.body)
                elif isinstance(s, WhileLoop):
                    _walk(s.body)
                elif isinstance(s, TryStmt):
                    _walk(s.try_body)
                    _walk(s.catch_body)
                elif isinstance(s, SpmdStmt):
                    _walk(s.body)

        _walk(stmts)
        return out

    @classmethod
    def _collect_assigned_vars(cls, stmts: Sequence[Stmt]) -> set[str]:
        out: set[str] = set()

        def _root_name(expr: Expr) -> str | None:
            cur: Expr = expr
            while isinstance(cur, (FieldAccess, IndexAccess, DynamicFieldAccess)):
                cur = cur.target
            return cur.name if isinstance(cur, Identifier) else None

        def _walk(body: Sequence[Stmt]) -> None:
            for s in body:
                if isinstance(s, Assign):
                    for t in s.targets:
                        rn = _root_name(t)
                        if rn is not None:
                            out.add(rn)
                elif isinstance(s, IfStmt):
                    _walk(s.then_body)
                    for br in s.elseif_branches:
                        _walk(br.body)
                    _walk(s.else_body)
                elif isinstance(s, SwitchStmt):
                    for c in s.cases:
                        _walk(c.body)
                    _walk(s.otherwise_body)
                elif isinstance(s, ForLoop):
                    out.add(s.var)
                    _walk(s.body)
                elif isinstance(s, WhileLoop):
                    _walk(s.body)
                elif isinstance(s, TryStmt):
                    _walk(s.try_body)
                    if s.catch_var:
                        out.add(s.catch_var)
                    _walk(s.catch_body)
                elif isinstance(s, SpmdStmt):
                    _walk(s.body)
                elif isinstance(s, (GlobalStmt, PersistentStmt)):
                    out.update(s.names)

        _walk(stmts)
        return out

    @classmethod
    def _collect_exist_var_names(cls, stmts: Sequence[Stmt]) -> set[str]:
        found: set[str] = set()

        def _walk_expr(e: Expr | None) -> None:
            if e is None:
                return
            if isinstance(e, Call):
                if (
                    isinstance(e.target, Identifier)
                    and e.target.name == "exist"
                    and len(e.args) >= 1
                    and isinstance(e.args[0], (CharLiteral, StringLiteral))
                ):
                    if len(e.args) == 1 or (
                        isinstance(e.args[1], (CharLiteral, StringLiteral))
                        and e.args[1].value.lower() == "var"
                    ):
                        found.add(e.args[0].value)
                _walk_expr(e.target)
                for a in e.args:
                    _walk_expr(a)
            elif isinstance(e, UnaryOp):
                _walk_expr(e.operand)
            elif isinstance(e, BinaryOp):
                _walk_expr(e.left)
                _walk_expr(e.right)
            elif isinstance(e, ColonExpr):
                _walk_expr(e.start)
                _walk_expr(e.step)
                _walk_expr(e.stop)
            elif isinstance(e, (MatrixLiteral, CellLiteral)):
                for row in e.rows:
                    for item in row:
                        _walk_expr(item)
            elif isinstance(e, FieldAccess):
                _walk_expr(e.target)
            elif isinstance(e, DynamicFieldAccess):
                _walk_expr(e.target)
                _walk_expr(e.field_expr)
            elif isinstance(e, IndexAccess):
                _walk_expr(e.target)
                for i in e.indices:
                    _walk_expr(i)
            elif isinstance(e, AnonymousFunc):
                _walk_expr(e.body)

        def _walk_stmts(body: Sequence[Stmt]) -> None:
            for s in body:
                if isinstance(s, Assign):
                    _walk_expr(s.value)
                elif isinstance(s, ExprStmt):
                    _walk_expr(s.expr)
                elif isinstance(s, IfStmt):
                    _walk_expr(s.condition)
                    _walk_stmts(s.then_body)
                    for br in s.elseif_branches:
                        _walk_expr(br.condition)
                        _walk_stmts(br.body)
                    _walk_stmts(s.else_body)
                elif isinstance(s, SwitchStmt):
                    _walk_expr(s.expr)
                    for c in s.cases:
                        _walk_stmts(c.body)
                    _walk_stmts(s.otherwise_body)
                elif isinstance(s, ForLoop):
                    _walk_expr(s.iterable)
                    _walk_stmts(s.body)
                elif isinstance(s, WhileLoop):
                    _walk_expr(s.condition)
                    _walk_stmts(s.body)
                elif isinstance(s, TryStmt):
                    _walk_stmts(s.try_body)
                    _walk_stmts(s.catch_body)
                elif isinstance(s, SpmdStmt):
                    _walk_stmts(s.body)

        _walk_stmts(stmts)
        return found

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

    @classmethod
    def _collect_free_vars(cls, expr: Expr) -> set[str]:
        if isinstance(expr, Identifier):
            return {expr.name}
        if isinstance(expr, UnaryOp):
            return cls._collect_free_vars(expr.operand)
        if isinstance(expr, BinaryOp):
            return cls._collect_free_vars(expr.left) | cls._collect_free_vars(expr.right)
        if isinstance(expr, ColonExpr):
            out: set[str] = set()
            for p in (expr.start, expr.step, expr.stop):
                if p is not None:
                    out |= cls._collect_free_vars(p)
            return out
        if isinstance(expr, (MatrixLiteral, CellLiteral)):
            out = set()
            for row in expr.rows:
                for item in row:
                    out |= cls._collect_free_vars(item)
            return out
        if isinstance(expr, FieldAccess):
            return cls._collect_free_vars(expr.target)
        if isinstance(expr, DynamicFieldAccess):
            return cls._collect_free_vars(expr.target) | cls._collect_free_vars(expr.field_expr)
        if isinstance(expr, SuperclassAccess):
            return cls._collect_free_vars(expr.target)
        if isinstance(expr, Call):
            out = cls._collect_free_vars(expr.target)
            for a in expr.args:
                out |= cls._collect_free_vars(a)
            return out
        if isinstance(expr, IndexAccess):
            out = cls._collect_free_vars(expr.target)
            for idx in expr.indices:
                out |= cls._collect_free_vars(idx)
            return out
        if isinstance(expr, AmbiguousAccess):
            out = cls._collect_free_vars(expr.target)
            for a in expr.args:
                out |= cls._collect_free_vars(a)
            return out
        if isinstance(expr, AnonymousFunc):
            inner_params = {p for p in expr.params if p != "~"}
            return cls._collect_free_vars(expr.body) - inner_params
        return set()

    def _expr(self, expr: Expr) -> str:
        if isinstance(expr, Identifier):
            name = expr.name
            if name == "nargout":
                if self._uses_nargout_var_stack and self._uses_nargout_var_stack[-1]:
                    return "_nargout"
                return "ml.nargout()"
            if name == "nargin":
                return "_nargin"
            if name in self._symbol_aliases and name not in self._local_vars:
                return self._symbol_aliases[name]
            if name in _BUILTIN_CONSTANTS and name not in self._local_vars:
                return f"ml.{name}"
            if name in _ZERO_ARG_CALLABLE_BUILTINS and name not in self._local_vars:
                return f"ml.{name}()"
            if name in self._class_names and name not in self._local_vars:
                return f"{_safe_ident(name)}()"
            if name in self._external_func_names and name not in self._local_vars:
                return f"{_safe_ident(name)}()"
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
            params_set = {p for p in expr.params if p != "~"}
            has_varargin = bool(expr.params and expr.params[-1] == "varargin")
            params = ", ".join(
                "*_varargin"
                if p == "varargin"
                else (f"_u{i}" if p == "~" else _safe_ident(p))
                for i, p in enumerate(expr.params)
            )
            free_locals = sorted(
                (self._collect_free_vars(expr.body) - params_set) & self._local_vars
            )
            self._local_vars_stack.append(self._local_vars | params_set)
            try:
                body_code = self._expr(expr.body)
            finally:
                self._local_vars_stack.pop()
            if has_varargin:
                inner = (
                    f"(lambda {params}: (lambda varargin: {body_code})"
                    "([list(_varargin)] if _varargin else []))"
                )
            else:
                inner = f"(lambda {params}: {body_code})"
            matlab_src = self._extract_anon_matlab_src(expr)
            tagged = f"ml.ml_anon({inner}, {matlab_src!r})"
            if free_locals:
                binds = ", ".join(f"{_safe_ident(v)}={_safe_ident(v)}" for v in free_locals)
                return f"(lambda {binds}: {tagged})()"
            return tagged

        if isinstance(expr, FuncHandle):
            if expr.target in _OP_FUNC_HANDLES:
                return _OP_FUNC_HANDLES[expr.target]
            if expr.target in _RUNTIME_BUILTINS:
                return f"ml.{_safe_ident(expr.target)}"
            if expr.target in self._symbol_aliases:
                return self._symbol_aliases[expr.target]
            if (
                expr.target in self._class_method_names
                and expr.target not in self._class_names
                and expr.target not in self._local_funcs
                and expr.target not in self._nested_funcs
            ):
                return f"(lambda *_a: ml.ml_dispatch({expr.target!r}, *_a))"
            return _safe_ident(expr.target)

        if isinstance(expr, MetaclassQuery):
            return repr(expr.target)

        if isinstance(expr, FieldAccess):
            dotted = self._dotted_name(expr)
            if dotted and dotted in self._symbol_aliases:
                return self._symbol_aliases[dotted]
            safe_field = _safe_ident(expr.field)
            if (
                isinstance(expr.target, Identifier)
                and expr.target.name in self._class_names
                and expr.target.name not in self._local_vars
            ):
                cls_ref = self._class_aliases.get(
                    expr.target.name, _safe_ident(expr.target.name)
                )
                return f"ml.ml_getfield({cls_ref}, {safe_field!r})"
            return f"ml.ml_getfield({self._expr(expr.target)}, {safe_field!r})"

        if isinstance(expr, DynamicFieldAccess):
            return f"ml.ml_getfield({self._expr(expr.target)}, str({self._expr(expr.field_expr)}))"

        if isinstance(expr, SuperclassAccess):
            return f"super({_safe_ident(expr.superclass)}, {self._expr(expr.target)})"

        if isinstance(expr, Call):
            return self._emit_call_expr(expr)

        if isinstance(expr, IndexAccess):
            target_code = self._emit_index_target(expr.target)
            if not expr.indices and not expr.is_cell:
                return f"{target_code}()"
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


    def _extract_anon_matlab_src(self, expr: AnonymousFunc) -> str:
        """Extract or reconstruct the canonical MATLAB ``func2str`` string for *expr*."""
        span = expr.span
        lines = self._source_lines
        if span is not None and lines is not None:
            if 1 <= span.start_line <= len(lines) and 1 <= span.end_line <= len(lines):
                if span.start_line == span.end_line:
                    raw = lines[span.start_line - 1][span.start_col : span.end_col]
                else:
                    parts = [lines[span.start_line - 1][span.start_col :]]
                    for ln in range(span.start_line, span.end_line - 1):
                        parts.append(lines[ln])
                    parts.append(lines[span.end_line - 1][: span.end_col])
                    raw = "\n".join(parts)
                norm = _normalize_matlab_anon_src(raw)
                if norm.startswith("@"):
                    return norm
        return _normalize_matlab_anon_src(_format_matlab_expr(expr))


def emit_module(
    module: Module,
    *,
    extra_imports: Sequence[str] = (),
    symbol_aliases: Mapping[str, str] | None = None,
    enclosing_class: str | None = None,
    private_aliases: Mapping[str, str] | None = None,
    source_text: str | None = None,
) -> str:
    """Emit Python/NumPy source code for an already-lowered ``Module`` IR."""
    return NumpyBackendVisitor(
        extra_imports=extra_imports,
        symbol_aliases=symbol_aliases,
        enclosing_class=enclosing_class,
        private_aliases=private_aliases,
        source_text=source_text,
    ).emit(module)


def translate_source(
    source: str,
    *,
    module_name: str = "<anonymous>",
    symbol_table: MatlabSymbolTable | None = None,
    extra_imports: Sequence[str] = (),
    symbol_aliases: Mapping[str, str] | None = None,
    enclosing_class: str | None = None,
) -> str:
    """Parse, lower, resolve, tag, and emit Python/NumPy code from MATLAB source text."""
    mod = lower_source(source, module_name=module_name, symbol_table=symbol_table)
    return emit_module(
        mod,
        extra_imports=extra_imports,
        symbol_aliases=symbol_aliases,
        enclosing_class=enclosing_class,
        source_text=source,
    )


def translate_file(
    path: Path | str,
    *,
    symbol_table: MatlabSymbolTable | None = None,
    extra_imports: Sequence[str] = (),
    symbol_aliases: Mapping[str, str] | None = None,
    enclosing_class: str | None = None,
) -> str:
    """Parse, lower, resolve, tag, and emit Python/NumPy code from a MATLAB ``.m`` file."""
    mod = lower_file(path, symbol_table=symbol_table)
    return emit_module(
        mod,
        extra_imports=extra_imports,
        symbol_aliases=symbol_aliases,
        enclosing_class=enclosing_class,
    )
