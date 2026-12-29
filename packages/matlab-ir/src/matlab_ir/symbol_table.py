"""MATLAB directory-tree symbol scanner (``+packages``, ``@classes``, functions, builtins)."""

from __future__ import annotations

import re
from collections.abc import Sequence
from dataclasses import dataclass, field
from pathlib import Path

MATLAB_BUILTINS: frozenset[str] = frozenset(
    {
        # Elementary math
        "abs", "acos", "acosd", "acosh", "acot", "acotd", "acoth", "acsc", "acscd", "acsch",
        "airy", "angle", "asec", "asecd", "asech", "asin", "asind", "asinh", "atan", "atan2",
        "atan2d", "atand", "atanh", "besselh", "besseli", "besselj", "besselk", "bessely",
        "beta", "betainc", "betaln", "ceil", "complex", "conj", "cos", "cosd", "cosh", "cot",
        "cotd", "coth", "csc", "cscd", "csch", "ellipj", "ellipke", "erf", "erfc", "erfcinv",
        "erfcx", "erfinv", "exp", "expm1", "fix", "floor", "gamma", "gammainc", "gammaln",
        "hypot", "imag", "log", "log10", "log1p", "log2", "mod", "nchoosek", "nextpow2",
        "nthroot", "pow2", "psi", "real",
        "rem", "round", "sec", "secd", "sech", "sign", "sin", "sind", "sinh", "sqrt", "tan",
        "tand", "tanh", "unwrap",
        # Constants & special values
        "eps", "false", "flintmax", "inf", "Inf", "intmax", "intmin", "nan", "NaN", "pi",
        "realmax", "realmin", "true",
        # Array creation & manipulation
        "accumarray", "blkdiag", "bsxfun", "cat", "circshift", "colon", "cumsum", "cumprod",
        "diag", "diff", "eye", "filter", "find", "flip", "fliplr", "flipud", "hankel", "horzcat",
        "ind2sub", "ipermute", "kron", "length", "linspace", "logspace", "max", "mean", "median",
        "meshgrid", "min", "ndgrid", "ndims", "nnz", "nonzeros", "numel", "ones", "permute",
        "prod", "repelem", "repmat", "reshape", "rot90", "shiftdim", "size", "sort", "sortrows",
        "spalloc", "sparse",
        "spdiags", "speye", "spones", "squeeze", "std", "sub2ind", "sum", "toeplitz", "tril",
        "triu", "var", "vertcat", "zeros",
        # Linear algebra & spectral
        "balance", "bicgstab", "chol", "cond", "condeig", "conv", "cross", "dct", "deconv",
        "det", "dot", "eig", "eigs", "expm", "fft", "fft2", "fftn", "fftshift", "full", "gmres",
        "hess", "idct", "ifft", "ifft2", "ifftn", "ifftshift", "inv", "linsolve", "logm", "lu",
        "minres", "mldivide", "mrdivide", "norm", "null", "orth", "pcg", "pinv", "polyfit",
        "polyval",
        "qr", "qz", "ordqz", "ordschur", "rsf2csf", "lyap", "dlyap", "rank", "rcond", "roots",
        "rref", "schur", "sqrtm", "svd", "svds", "sylvester",
        "trace", "vecnorm",
        # Logical, relational & predicates
        "all", "and", "any", "bitand", "bitget", "bitor", "bitset", "bitshift", "bitxor", "eq",
        "ge", "gt", "isa", "iscell", "iscellstr", "ischar", "iscolumn", "isempty", "isequal",
        "isequaln", "isfield", "isfinite", "isfloat", "ishandle", "isinf", "isinteger",
        "islogical", "ismatrix", "ismember", "isnan", "isnumeric", "isobject", "isreal",
        "isrow", "isscalar", "issparse", "isstring", "isstruct", "isvector", "le", "lt", "ne",
        "not", "or", "xor",
        # Set operations
        "intersect", "ismembertol", "setdiff", "setxor", "union", "unique",
        # Types, cells, structs, strings
        "cell", "cell2mat", "cell2struct", "cellfun", "char", "compose", "contains", "deal",
        "double", "endsWith", "erase", "fieldnames", "func2str", "getfield", "int16", "int32",
        "int64", "int8", "int2str", "join", "logical", "lower", "mat2cell", "mat2str", "num2cell",
        "num2str", "regexprep", "regexp", "replace", "rmfield", "setfield", "single", "split",
        "sprintf", "startsWith", "str2double", "str2func", "str2num", "strcat", "strcmp",
        "strcmpi", "strfind", "string", "strjoin", "strncmp", "strncmpi", "strrep", "strsplit",
        "strtrim", "struct", "struct2cell", "structfun", "uint16", "uint32", "uint64", "uint8",
        "upper",
        # Function invocation, introspection, error handling
        "addOptional", "addParamValue", "addParameter", "addRequired", "arrayfun", "assert",
        "class", "dbstack", "disp", "display", "error", "eval", "evalc", "evalin", "assignin",
        "exist", "feval", "fprintf", "functions", "getReport", "inputParser", "MException",
        "metaclass", "methods", "mfilename", "nargin", "narginchk", "nargout", "nargoutchk",
        "onCleanup", "parse", "properties", "rethrow", "subsasgn", "subsref", "superclasses",
        "throw", "throwAsCaller", "validateattributes", "varargin", "varargout", "verLessThan",
        "warning", "which",
        # RNG, timing, numerical solvers
        "fminbnd", "fminsearch", "fzero", "optimset", "integral", "integral2", "interp1", "interp2",
        "pol2cart", "cart2pol", "contourc",
        "deval", "ode113", "ode15s", "ode23", "ode45", "ode78", "ode89", "odeset", "quad",
        "quadgk", "rand", "randi", "randn",
        "randperm", "rng", "tic", "toc",
        # I/O, filesystem, environment, plotting
        "addpath", "axis", "box", "cd", "cla", "clear", "clf", "close", "colorbar", "colormap",
        "contour", "contourf", "delete", "dir", "drawnow", "fclose", "feof", "fgetl", "fgets",
        "figure", "fileparts", "fill", "fopen", "format", "fread", "fullfile", "fwrite", "gca",
        "gcf", "genpath", "get", "grid", "hold", "imagesc", "input", "isfile", "isfolder",
        "legend", "lighting", "load", "material", "mesh", "mkdir", "pause", "pcolor", "plot",
        "plot3", "pwd", "quiver", "rmpath", "save", "scatter", "semilogx", "semilogy", "loglog",
        "set", "shading", "shg", "subplot", "surf", "surfc", "title", "view", "who", "whos",
        "xlabel", "xlim", "ylabel", "ylim", "zlabel", "zlim",
    }
)

_CLASSDEF_HEADER_RE = re.compile(
    r"^\s*classdef\b(?:\s*\([^)]*\))?\s+([A-Za-z]\w*)(?:\s*<\s*([^\n%]+))?",
    re.MULTILINE,
)
_FUNC_DECL_RE = re.compile(
    r"^\s*function\b(?:\s*(?:\[[^\]]*\]|[A-Za-z]\w*|~)\s*=\s*)?([A-Za-z]\w*(?:\.[A-Za-z]\w*)?)",
    re.MULTILINE,
)
_BLOCK_HEADER_RE = re.compile(
    r"^\s*(properties|methods|events|enumeration)\b(?:\s*\(([^)]*)\))?",
    re.MULTILINE,
)
_PROP_LINE_RE = re.compile(r"^\s*([A-Za-z]\w*)\b")


@dataclass(frozen=True, slots=True)
class MatlabClassInfo:
    """Metadata collected from a MATLAB ``@Class`` directory and/or ``classdef`` file."""

    name: str
    package: str | None = None
    directory: Path | None = None
    methods: frozenset[str] = field(default_factory=frozenset)
    static_methods: frozenset[str] = field(default_factory=frozenset)
    properties: frozenset[str] = field(default_factory=frozenset)
    superclasses: tuple[str, ...] = ()

    @property
    def qualified_name(self) -> str:
        return f"{self.package}.{self.name}" if self.package else self.name


def _scan_classdef_file(path: Path) -> tuple[tuple[str, ...], set[str], set[str], set[str]]:
    """Lightweight regex extraction of superclasses, methods, static methods, and properties."""
    try:
        text = path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return (), set(), set(), set()

    superclasses: tuple[str, ...] = ()
    hdr = _CLASSDEF_HEADER_RE.search(text)
    if hdr and hdr.group(2):
        raw_supers = hdr.group(2).strip()
        superclasses = tuple(part.strip() for part in raw_supers.split("&") if part.strip())

    methods: set[str] = set()
    static_methods: set[str] = set()
    props: set[str] = set()

    # Extract all inline function declarations in the file
    for m in _FUNC_DECL_RE.finditer(text):
        fname = m.group(1)
        if "." not in fname:
            methods.add(fname)

    # Scan properties and methods blocks for property names and Static methods
    lines = text.splitlines()
    in_block: str | None = None
    is_static_block = False
    block_depth = 0
    for line in lines:
        stripped = line.split("%", 1)[0].strip()
        if not stripped:
            continue
        if in_block is None:
            bm = _BLOCK_HEADER_RE.match(stripped)
            if bm:
                in_block = bm.group(1)
                attrs = bm.group(2) or ""
                is_static_block = bool(
                    re.search(r"\bStatic\b(?:\s*=\s*(?:true|1))?", attrs)
                    and not re.search(r"\bStatic\s*=\s*(?:false|0)\b", attrs)
                    and not re.search(r"~\s*Static\b", attrs)
                )
                block_depth = 1
            continue

        # Track nested end-bearing blocks inside methods/properties
        if re.match(r"^(?:function|if|for|parfor|while|switch|try|spmd|arguments)\b", stripped):
            if in_block == "methods" and stripped.startswith("function"):
                fm = _FUNC_DECL_RE.match(stripped)
                if fm and "." not in fm.group(1):
                    methods.add(fm.group(1))
                    if is_static_block:
                        static_methods.add(fm.group(1))
            block_depth += 1
            continue

        if re.match(r"^end\b", stripped):
            block_depth -= 1
            if block_depth <= 0:
                in_block = None
                is_static_block = False
            continue

        if in_block == "properties" and block_depth == 1:
            pm = _PROP_LINE_RE.match(stripped)
            if pm:
                props.add(pm.group(1))
        elif in_block == "methods" and block_depth == 1:
            # External method declaration without `function`, e.g., `D = baryDiffMat(x, w);`
            decl_match = re.match(
                r"^(?:(?:\[[^\]]*\]|[A-Za-z]\w*|~)\s*=\s*)?([A-Za-z]\w*)\s*(?:\(|;|$)",
                stripped,
            )
            if decl_match:
                mname = decl_match.group(1)
                methods.add(mname)
                if is_static_block:
                    static_methods.add(mname)

    return superclasses, methods, static_methods, props


class MatlabSymbolTable:
    """Index of MATLAB symbols discovered from workspace directories and builtins."""

    def __init__(
        self,
        *,
        builtins: frozenset[str] = MATLAB_BUILTINS,
        classes: dict[str, MatlabClassInfo] | None = None,
        packages: set[str] | None = None,
        package_members: set[str] | None = None,
        workspace_functions: set[str] | None = None,
        private_helpers: dict[Path, frozenset[str]] | None = None,
    ) -> None:
        self.builtins: frozenset[str] = builtins
        self.classes: dict[str, MatlabClassInfo] = classes or {}
        self.packages: set[str] = packages or set()
        self.package_members: set[str] = package_members or set()
        self.workspace_functions: set[str] = workspace_functions or set()
        self.private_helpers: dict[Path, frozenset[str]] = private_helpers or {}
        self._all_class_methods: frozenset[str] = frozenset(
            m for info in self.classes.values() for m in info.methods
        )
        self._all_class_properties: frozenset[str] = frozenset(
            p for info in self.classes.values() for p in info.properties
        )

    @classmethod
    def from_directories(cls, roots: Sequence[Path | str]) -> MatlabSymbolTable:
        """Scan one or more MATLAB source roots (e.g. ``vendor/chebfun``)."""
        classes: dict[str, MatlabClassInfo] = {}
        packages: set[str] = set()
        package_members: set[str] = set()
        workspace_functions: set[str] = set()
        private_helpers: dict[Path, frozenset[str]] = {}

        def _scan_dir(directory: Path, pkg_prefix: str | None) -> None:
            if not directory.is_dir():
                return

            priv_dir = directory / "private"
            if priv_dir.is_dir():
                private_helpers[directory.resolve()] = frozenset(
                    p.stem for p in priv_dir.glob("*.m")
                )

            for entry in sorted(directory.iterdir()):
                name = entry.name
                if name.startswith(".") or name in ("tests", "private"):
                    continue

                if entry.is_dir() and name.startswith("+"):
                    sub_pkg = name[1:]
                    full_pkg = f"{pkg_prefix}.{sub_pkg}" if pkg_prefix else sub_pkg
                    packages.add(full_pkg)
                    if pkg_prefix is None:
                        packages.add(sub_pkg)
                    _scan_dir(entry, full_pkg)

                elif entry.is_dir() and name.startswith("@"):
                    cls_name = name[1:]
                    dir_methods = {p.stem for p in entry.glob("*.m")}
                    classdef_file = entry / f"{cls_name}.m"
                    supers: tuple[str, ...] = ()
                    file_methods: set[str] = set()
                    static_methods: set[str] = set()
                    props: set[str] = set()
                    if classdef_file.is_file():
                        supers, file_methods, static_methods, props = _scan_classdef_file(
                            classdef_file
                        )
                    priv_sub = entry / "private"
                    if priv_sub.is_dir():
                        private_helpers[entry.resolve()] = frozenset(
                            p.stem for p in priv_sub.glob("*.m")
                        )
                    info = MatlabClassInfo(
                        name=cls_name,
                        package=pkg_prefix,
                        directory=entry.resolve(),
                        methods=frozenset(dir_methods | file_methods),
                        static_methods=frozenset(static_methods),
                        properties=frozenset(props),
                        superclasses=supers,
                    )
                    classes[info.qualified_name] = info
                    if pkg_prefix:
                        package_members.add(info.qualified_name)

                elif entry.is_file() and entry.suffix == ".m":
                    stem = entry.stem
                    if pkg_prefix is not None:
                        package_members.add(f"{pkg_prefix}.{stem}")
                    else:
                        workspace_functions.add(stem)

                    # Also detect standalone classdef .m files outside @folders
                    try:
                        head = entry.read_text(encoding="utf-8", errors="ignore")[:2048]
                    except OSError:
                        head = ""
                    if _CLASSDEF_HEADER_RE.search(head) and stem not in classes:
                        supers, file_methods, static_methods, props = _scan_classdef_file(entry)
                        info = MatlabClassInfo(
                            name=stem,
                            package=pkg_prefix,
                            directory=directory.resolve(),
                            methods=frozenset(file_methods),
                            static_methods=frozenset(static_methods),
                            properties=frozenset(props),
                            superclasses=supers,
                        )
                        classes[info.qualified_name] = info

        for root in roots:
            _scan_dir(Path(root).resolve(), None)

        return cls(
            classes=classes,
            packages=packages,
            package_members=package_members,
            workspace_functions=workspace_functions,
            private_helpers=private_helpers,
        )

    def is_builtin(self, name: str) -> bool:
        return name in self.builtins

    def is_class(self, name: str) -> bool:
        return name in self.classes

    def is_package(self, name: str) -> bool:
        return name in self.packages

    def is_package_member(self, qualified_name: str) -> bool:
        return qualified_name in self.package_members

    def is_workspace_function(self, name: str) -> bool:
        return name in self.workspace_functions

    def get_ancestors(self, class_name: str) -> tuple[str, ...]:
        """Return superclass names reachable from *class_name* in BFS order (excluding self)."""
        visited: set[str] = {class_name}
        ancestors: list[str] = []
        queue: list[str] = []
        info = self.classes.get(class_name)
        if info is not None:
            queue.extend(info.superclasses)
        while queue:
            current = queue.pop(0)
            if current in visited:
                continue
            visited.add(current)
            ancestors.append(current)
            cur_info = self.classes.get(current)
            if cur_info is not None:
                queue.extend(cur_info.superclasses)
        return tuple(ancestors)

    def is_handle_class(self, class_name: str) -> bool:
        """True if *class_name* or any ancestor inherits from MATLAB ``handle``."""
        return "handle" in self.get_ancestors(class_name)

    def is_static_method(self, class_name: str, method_name: str) -> bool:
        """True if *method_name* is declared ``Static`` on *class_name* or any ancestor."""
        for cname in (class_name, *self.get_ancestors(class_name)):
            info = self.classes.get(cname)
            if info is not None and method_name in info.static_methods:
                return True
        return False

    def all_class_methods(self, class_name: str) -> frozenset[str]:
        """Return all method names defined on *class_name* or any ancestor."""
        methods: set[str] = set()
        for cname in (class_name, *self.get_ancestors(class_name)):
            info = self.classes.get(cname)
            if info is not None:
                methods.update(info.methods)
        return frozenset(methods)

    def private_helpers_for_class(self, class_name: str) -> frozenset[str]:
        """Return private helper names in ``@<class_name>/private/``."""
        info = self.classes.get(class_name)
        if info is None or info.directory is None:
            return frozenset()
        return self.private_helpers.get(info.directory.resolve(), frozenset())

    def is_class_method(self, class_name: str, method_name: str) -> bool:
        return method_name in self.all_class_methods(class_name)

    def is_class_property(self, class_name: str, prop_name: str) -> bool:
        for cname in (class_name, *self.get_ancestors(class_name)):
            info = self.classes.get(cname)
            if info is not None and prop_name in info.properties:
                return True
        return False

    def is_any_class_method(self, name: str) -> bool:
        return name in self._all_class_methods

    def is_any_class_property(self, name: str) -> bool:
        return name in self._all_class_properties

    def is_private_helper(self, source_path: str | None, name: str) -> bool:
        if not source_path:
            return False
        parent = Path(source_path).resolve().parent
        helpers = self.private_helpers.get(parent)
        if helpers is not None and name in helpers:
            return True
        # A file inside `<dir>/private/` can call sibling private helpers in `<dir>/private/`.
        if parent.name == "private":
            parent_helpers = self.private_helpers.get(parent.parent)
            if parent_helpers is not None and name in parent_helpers:
                return True
        return False
