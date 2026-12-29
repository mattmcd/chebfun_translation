"""Expanded MATLAB standard library shims on pure NumPy/SciPy (Pyodide-safe)."""

from __future__ import annotations

import builtins as _py_builtins
import inspect
import math
import re
import sys
import time
from collections.abc import Callable
from typing import Any

import numpy as np
from numpy.typing import NDArray
from scipy import integrate as sp_integrate
from scipy import interpolate as sp_interpolate
from scipy import linalg as sp_linalg
from scipy import optimize as sp_optimize
from scipy import signal as sp_signal
from scipy import sparse as sp_sparse
from scipy import special as sp_special
from scipy.fft import dct as sp_dct
from scipy.fft import idct as sp_idct
from scipy.sparse import linalg as sp_sparse_linalg

from matlab_runtime_numpy.array import (
    _squeeze_trailing_singletons,
    ml_array,
    ml_bool,
    ml_empty,
    ml_int,
    ml_scalar,
)
from matlab_runtime_numpy.context import (
    MatlabError,
    MatlabHandleObject,
    MatlabObject,
    MatlabStruct,
    ml_dispatch,
    ml_find_method_owner,
    ml_object_class,
    ml_return,
    nargout,
    nargout_context,
)

# =========================================================================
# Constants & Constant-Function Forms (NaN(m,n), Inf(m,n), true(m,n), eps(x))
# =========================================================================

realmax: float = float(np.finfo(np.float64).max)
realmin: float = float(np.finfo(np.float64).tiny)
flintmax: float = float(2**53)


def ml_realmax(*_args: Any) -> NDArray[np.float64]:
    return ml_array(realmax)


def ml_realmin(*_args: Any) -> NDArray[np.float64]:
    return ml_array(realmin)


def ml_flintmax(*_args: Any) -> NDArray[np.float64]:
    return ml_array(flintmax)


def _shape_from_args(args: tuple[Any, ...]) -> tuple[int, ...]:
    filtered = [a for a in args if not isinstance(a, str)]
    if not filtered:
        return (1, 1)
    if len(filtered) == 1:
        a = ml_array(filtered[0])
        if a.size == 1:
            n = _py_builtins.max(0, ml_int(a))
            return (n, n)
        shape_list = [_py_builtins.max(0, ml_int(v)) for v in a.ravel(order="F")]
    else:
        shape_list = [_py_builtins.max(0, ml_int(a)) for a in filtered]
    while len(shape_list) > 2 and shape_list[-1] == 1:
        shape_list.pop()
    return tuple(shape_list)


def ml_nan(*args: Any) -> NDArray[np.float64]:
    return np.full(_shape_from_args(args), np.nan, dtype=np.float64)


def ml_inf(*args: Any) -> NDArray[np.float64]:
    return np.full(_shape_from_args(args), np.inf, dtype=np.float64)


def ml_true(*args: Any) -> NDArray[np.bool_]:
    return np.ones(_shape_from_args(args), dtype=np.bool_)


def ml_false(*args: Any) -> NDArray[np.bool_]:
    return np.zeros(_shape_from_args(args), dtype=np.bool_)


def ml_eps(*args: Any) -> NDArray[np.float64]:
    if not args:
        return ml_array(float(np.finfo(np.float64).eps))
    arg = args[0]
    if isinstance(arg, str):
        if arg.lower() == "single":
            return ml_array(float(np.finfo(np.float32).eps))
        return ml_array(float(np.finfo(np.float64).eps))
    a = np.abs(ml_array(arg).astype(np.float64))
    return np.asarray(np.spacing(a), dtype=np.float64)


def intmax(cls_name: str = "int32") -> NDArray[np.float64]:
    info_map: dict[str, Any] = {
        "int8": np.int8,
        "int16": np.int16,
        "int32": np.int32,
        "int64": np.int64,
        "uint8": np.uint8,
        "uint16": np.uint16,
        "uint32": np.uint32,
        "uint64": np.uint64,
    }
    dt = info_map.get(str(cls_name).lower(), np.int32)
    return ml_array(float(np.iinfo(dt).max))


def intmin(cls_name: str = "int32") -> NDArray[np.float64]:
    info_map: dict[str, Any] = {
        "int8": np.int8,
        "int16": np.int16,
        "int32": np.int32,
        "int64": np.int64,
        "uint8": np.uint8,
        "uint16": np.uint16,
        "uint32": np.uint32,
        "uint64": np.uint64,
    }
    dt = info_map.get(str(cls_name).lower(), np.int32)
    return ml_array(float(np.iinfo(dt).min))


# =========================================================================
# RNG & Version Emulation
# =========================================================================

_RNG: np.random.RandomState = np.random.RandomState(0)


def rng(*args: Any) -> MatlabStruct:
    """MATLAB ``rng(seed)`` / ``rng('default')`` / ``rng(seed, 'twister')``."""
    global _RNG
    prev = MatlabStruct(Type="twister", Seed=0, State=_RNG.get_state())
    if not args:
        return prev
    first = args[0]
    if isinstance(first, MatlabStruct) and "State" in first:
        _RNG.set_state(first.State)
    elif isinstance(first, str):
        key = first.lower()
        if key == "default":
            _RNG = np.random.RandomState(0)
        elif key == "shuffle":
            _RNG = np.random.RandomState()
    else:
        _RNG = np.random.RandomState(int(ml_int(first)) % (2**32))
    return prev


def rand(*args: Any) -> NDArray[np.float64]:
    shape = _shape_from_args(args)
    # MATLAB fills in column-major order
    total = int(np.prod(shape))
    vals = _RNG.rand(total)
    return vals.reshape(shape, order="F")


def randn(*args: Any) -> NDArray[np.float64]:
    shape = _shape_from_args(args)
    total = int(np.prod(shape))
    vals = _RNG.randn(total)
    return vals.reshape(shape, order="F")


def randi(imax: Any, *args: Any) -> NDArray[np.float64]:
    im = ml_array(imax).ravel(order="F")
    lo, hi = (1, ml_int(im[0])) if im.size == 1 else (ml_int(im[0]), ml_int(im[1]))
    shape = _shape_from_args(args) if args else (1, 1)
    total = int(np.prod(shape))
    vals = _RNG.randint(lo, hi + 1, size=total).astype(np.float64)
    return vals.reshape(shape, order="F")


def randperm(n: Any, k: Any = None) -> NDArray[np.float64]:
    n_int = ml_int(n)
    perm = (_RNG.permutation(n_int) + 1).astype(np.float64)
    if k is not None:
        perm = perm[: ml_int(k)]
    return perm.reshape((1, perm.size))


def verLessThan(toolbox: str, version: str) -> NDArray[np.bool_]:
    """Emulate MATLAB R2026a (version 26.1) for version checks."""
    if str(toolbox).lower() != "matlab":
        return np.array([[False]], dtype=np.bool_)
    parts = [int(p) for p in str(version).split(".") if p.isdigit()]
    target = (parts[0] if parts else 0, parts[1] if len(parts) > 1 else 0)
    current = (26, 1)
    return np.array([[current < target]], dtype=np.bool_)


# =========================================================================
# Predicates, Strings, Structs & Introspection
# =========================================================================


def _obj_dispatch(name: str, args: tuple[Any, ...]) -> tuple[bool, Any]:
    owner = ml_find_method_owner(name, args)
    if owner is not None:
        cls, attr = owner
        return True, getattr(cls, attr)(*args)
    return False, None


def isfield(s: Any, field_name: Any) -> NDArray[np.bool_]:
    if isinstance(s, MatlabStruct):
        return np.array([[str(field_name) in s]], dtype=np.bool_)
    if isinstance(s, dict):
        return np.array([[str(field_name) in s]], dtype=np.bool_)
    return np.array([[False]], dtype=np.bool_)


def fieldnames(s: Any) -> list[list[str]]:
    if isinstance(s, np.ndarray) and s.dtype == object and s.size > 0:
        s = s.flat[0]
    if isinstance(s, MatlabStruct):
        return [[k] for k in s.keys()]
    if isinstance(s, MatlabObject):
        if hasattr(s, "to_dict") and callable(s.to_dict):
            return [[str(k)] for k in s.to_dict().keys()]
        return [[k] for k in s.__dict__.keys() if not k.startswith("_")]
    if isinstance(s, dict):
        return [[str(k)] for k in s.keys()]
    return []


def getfield(s: Any, field_name: Any) -> Any:
    return getattr(s, str(field_name))


def setfield(s: Any, field_name: Any, val: Any) -> Any:
    out = s.copy() if hasattr(s, "copy") else s
    setattr(out, str(field_name), val)
    return out


def rmfield(s: Any, field_name: Any) -> MatlabStruct:
    if isinstance(s, MatlabStruct):
        d = s.to_dict()
        names = [field_name] if isinstance(field_name, str) else list(field_name)
        for nm in names:
            d.pop(str(nm), None)
        return MatlabStruct(**d)
    msg = f"rmfield requires MatlabStruct, got {type(s).__name__}"
    raise TypeError(msg)


def isscalar(x: Any) -> NDArray[np.bool_]:
    cls = ml_object_class(x)
    if cls is not None:
        if hasattr(cls, "isscalar"):
            return np.array([[bool(ml_scalar(cls.isscalar(x)))]], dtype=np.bool_)
        if hasattr(cls, "size"):
            with nargout_context(1):
                sz = ml_array(cls.size(x)).ravel()
            return np.array([[sz.size >= 2 and bool(np.all(sz == 1))]], dtype=np.bool_)
        return np.array(
            [[isinstance(x, MatlabObject) or (isinstance(x, np.ndarray) and x.size == 1)]],
            dtype=np.bool_,
        )
    if isinstance(x, (int, float, complex, bool, np.number, np.bool_)):
        return np.array([[True]], dtype=np.bool_)
    if isinstance(x, np.ndarray):
        return np.array([[x.size == 1]], dtype=np.bool_)
    return np.array([[isinstance(x, MatlabStruct)]], dtype=np.bool_)


def isvector(x: Any) -> NDArray[np.bool_]:
    a = ml_array(x)
    return np.array([[a.ndim == 2 and (a.shape[0] == 1 or a.shape[1] == 1)]], dtype=np.bool_)


def isrow(x: Any) -> NDArray[np.bool_]:
    a = ml_array(x)
    return np.array([[a.ndim == 2 and a.shape[0] == 1]], dtype=np.bool_)


def iscolumn(x: Any) -> NDArray[np.bool_]:
    a = ml_array(x)
    return np.array([[a.ndim == 2 and a.shape[1] == 1]], dtype=np.bool_)


def ismatrix(x: Any) -> NDArray[np.bool_]:
    a = ml_array(x)
    return np.array([[a.ndim == 2]], dtype=np.bool_)


def isfloat(x: Any) -> NDArray[np.bool_]:
    if isinstance(x, (float, complex, int, np.floating, np.complexfloating, np.integer)):
        return np.array([[True]], dtype=np.bool_)
    if isinstance(x, np.ndarray) and (
        np.issubdtype(x.dtype, np.floating) or np.issubdtype(x.dtype, np.complexfloating)
    ):
        return np.array([[True]], dtype=np.bool_)
    return np.array([[False]], dtype=np.bool_)


def isinteger(x: Any) -> NDArray[np.bool_]:
    return np.array(
        [[isinstance(x, np.ndarray) and np.issubdtype(x.dtype, np.integer)]], dtype=np.bool_
    )


def isobject(x: Any) -> NDArray[np.bool_]:
    return np.array([[ml_object_class(x) is not None]], dtype=np.bool_)


def isstring(x: Any) -> NDArray[np.bool_]:
    return np.array([[False]], dtype=np.bool_)


def iscellstr(x: Any) -> NDArray[np.bool_]:
    if not isinstance(x, list):
        return np.array([[False]], dtype=np.bool_)
    flat = [v for row in (x if x and isinstance(x[0], list) else [x]) for v in row]
    return np.array([[all(isinstance(v, str) for v in flat)]], dtype=np.bool_)


def _unwrap_lazy(x: Any) -> Any:
    if hasattr(x, "_resolve") and callable(x._resolve):
        return x._resolve()
    if hasattr(x, "_get") and callable(x._get):
        return x._get()
    return x


def isequal(*args: Any) -> NDArray[np.bool_]:
    if len(args) < 2:
        return np.array([[True]], dtype=np.bool_)
    ok, res = _obj_dispatch("isequal", args)
    if ok:
        return np.array([[bool(ml_scalar(res))]], dtype=np.bool_)
    first = _unwrap_lazy(args[0])
    for other_raw in args[1:]:
        other = _unwrap_lazy(other_raw)
        if isinstance(first, MatlabObject) and isinstance(other, MatlabObject):
            if type(first) is not type(other):
                return np.array([[False]], dtype=np.bool_)
            d1, d2 = vars(first), vars(other)
            if d1.keys() != d2.keys():
                return np.array([[False]], dtype=np.bool_)
            for k in d1:
                if not bool(isequal(d1[k], d2[k])[0, 0]):
                    return np.array([[False]], dtype=np.bool_)
            continue
        if callable(first) or callable(other):
            if first != other:
                return np.array([[False]], dtype=np.bool_)
            continue
        if isinstance(first, str) and isinstance(other, str):
            if first != other:
                return np.array([[False]], dtype=np.bool_)
            continue
        if isinstance(first, MatlabStruct) and isinstance(other, MatlabStruct):
            if first.keys() != other.keys():
                return np.array([[False]], dtype=np.bool_)
            for k in first.keys():
                if not bool(isequal(getattr(first, k), getattr(other, k))[0, 0]):
                    return np.array([[False]], dtype=np.bool_)
            continue
        if isinstance(first, list) and isinstance(other, list):
            if len(first) != len(other):
                return np.array([[False]], dtype=np.bool_)
            for a, b in zip(first, other, strict=True):
                if not bool(isequal(a, b)[0, 0]):
                    return np.array([[False]], dtype=np.bool_)
            continue
        if isinstance(first, (MatlabObject, str, list, MatlabStruct)) != isinstance(
            other, (MatlabObject, str, list, MatlabStruct)
        ):
            return np.array([[False]], dtype=np.bool_)
        a1, a2 = ml_array(first), ml_array(other)
        if a1.shape != a2.shape or not bool(np.array_equal(a1, a2)):
            return np.array([[False]], dtype=np.bool_)
    return np.array([[True]], dtype=np.bool_)


def isequaln(*args: Any) -> NDArray[np.bool_]:
    if len(args) < 2:
        return np.array([[True]], dtype=np.bool_)
    first = args[0]
    for other in args[1:]:
        a1, a2 = ml_array(first), ml_array(other)
        if a1.shape != a2.shape or not bool(np.array_equal(a1, a2, equal_nan=True)):
            return np.array([[False]], dtype=np.bool_)
    return np.array([[True]], dtype=np.bool_)


def class_(x: Any) -> str:
    cls = ml_object_class(x)
    if cls is not None:
        return cls.__name__
    if isinstance(x, MatlabStruct):
        return "struct"
    if isinstance(x, str):
        return "char"
    if isinstance(x, list):
        return "cell"
    if isinstance(x, (bool, np.bool_)) or (isinstance(x, np.ndarray) and x.dtype == np.bool_):
        return "logical"
    if callable(x):
        return "function_handle"
    return "double"


def ml_anon(fn: Callable[..., Any], matlab_src: str) -> Callable[..., Any]:
    """Attach canonical MATLAB source string metadata to an emitted anonymous lambda."""
    fn._matlab_src = matlab_src  # type: ignore[attr-defined]
    return fn


def func2str(fn: Any) -> str:
    if isinstance(fn, str):
        return fn
    if hasattr(fn, "_get") and callable(fn._get):
        fn = fn._get()
    matlab_src = getattr(fn, "_matlab_src", None)
    if isinstance(matlab_src, str) and matlab_src:
        return matlab_src
    inline_info = getattr(fn, "_matlab_inline_info", None)
    if inline_info is not None:
        src, params, _captured = inline_info
        return f"@({','.join(params)}){src}"
    mod = getattr(fn, "__module__", "") or ""
    name = getattr(fn, "__name__", "") or ""
    if mod.startswith("chebfun_target.translated.chebfun.ode") and name.startswith("ode"):
        return f"chebfun.{name}"
    if name == "<lambda>":
        try:
            sig = inspect.signature(fn)
            params = [
                p.name
                for p in sig.parameters.values()
                if p.kind
                in (inspect.Parameter.POSITIONAL_ONLY, inspect.Parameter.POSITIONAL_OR_KEYWORD)
                and p.default is inspect.Parameter.empty
            ]
            if not params:
                params = [p.name for p in sig.parameters.values()]
            param_str = ",".join(params)
            try:
                src = inspect.getsource(fn).strip()
                # Normalize translated ml.ml_cell_get(u, k) back to u{k} for numVars parsing
                src = re.sub(r"ml\.ml_cell_get\(\s*(\w+)\s*,\s*(\d+)\s*\)", r"\1{\2}", src)
            except (OSError, TypeError):
                src = ""
            return f"@({param_str}){src}"
        except (TypeError, ValueError):
            return "@()lambda"
    return name or str(fn)


def functions(fn: Any) -> MatlabStruct:
    """MATLAB ``functions(fh)`` metadata struct for a function handle."""
    import types

    if hasattr(fn, "_get") and callable(fn._get):
        fn = fn._get()
    is_anon = callable(fn) and (
        getattr(fn, "__name__", "") == "<lambda>"
        or hasattr(fn, "_matlab_src")
        or hasattr(fn, "_matlab_inline_info")
    )
    if is_anon:
        wrk: dict[str, Any] = {}
        inline_info = getattr(fn, "_matlab_inline_info", None)
        if inline_info is not None:
            _src, _params, captured = inline_info
            if isinstance(captured, dict):
                for k, v in captured.items():
                    if (
                        isinstance(k, str)
                        and not k.startswith("_")
                        and not isinstance(v, (types.ModuleType, type))
                        and not (hasattr(v, "_get") and callable(v._get))
                    ):
                        wrk[k] = v
        try:
            cvars = inspect.getclosurevars(fn)
            for k, v in cvars.nonlocals.items():
                if (
                    isinstance(k, str)
                    and not k.startswith("_")
                    and not isinstance(v, (types.ModuleType, type))
                    and not (hasattr(v, "_get") and callable(v._get))
                ):
                    wrk[k] = v
        except (TypeError, ValueError):
            pass
        return MatlabStruct(
            function=func2str(fn),
            type="anonymous",
            file="",
            workspace=[[MatlabStruct(**wrk)]],
        )
    return MatlabStruct(
        function=func2str(fn),
        type="simple",
        file="",
    )


def nargin(fn: Any) -> NDArray[np.float64]:
    """MATLAB ``nargin(fh)`` returning input argument count of a function or object."""
    ok, res = _obj_dispatch("nargin", (fn,))
    if ok:
        return ml_array(res)
    if isinstance(fn, str):
        fn = str2func(fn)
    if hasattr(fn, "_get") and callable(fn._get):
        fn = fn._get()
    if not callable(fn):
        return ml_array(0.0)
    try:
        sig = inspect.signature(fn)
    except (TypeError, ValueError):
        return ml_array(1.0)
    n_pos = 0
    has_varargs = False
    for p in sig.parameters.values():
        if p.kind == inspect.Parameter.VAR_POSITIONAL:
            if p.name in ("_varargin", "varargin", "args"):
                has_varargs = True
        elif p.kind in (
            inspect.Parameter.POSITIONAL_ONLY,
            inspect.Parameter.POSITIONAL_OR_KEYWORD,
        ):
            n_pos += 1
    if has_varargs:
        return ml_array(float(-(n_pos + 1)))
    return ml_array(float(n_pos))


def str2func(name: Any) -> Any:
    import importlib

    import matlab_runtime_numpy as ml

    if callable(name):
        return name
    sname = str(name).strip()
    if sname.startswith("@"):
        return eval_(sname)
    if hasattr(ml, sname):
        return getattr(ml, sname)
    # Handle dotted ClassName.methodName references (e.g. 'chebtech2.coeffs2vals')
    if "." in sname:
        cls_part, meth_part = sname.split(".", 1)
        for pkg_root in ("chebfun_target.translated", "chebfun_nd.translated"):
            for mod_path in (
                f"{pkg_root}.{cls_part}._class",
                f"{pkg_root}.{cls_part}",
            ):
                try:
                    mod = importlib.import_module(mod_path)
                    cls_obj = getattr(mod, cls_part, None)
                    if cls_obj is not None and hasattr(cls_obj, meth_part):
                        return getattr(cls_obj, meth_part)
                except Exception:
                    pass
    # Resolve translated Chebfun classes/functions if chebfun_target or chebfun_nd is installed
    for mod_path in (
        f"chebfun_target.translated.{sname}._class",
        f"chebfun_target.translated.{sname}",
        f"chebfun_nd.translated.{sname}._class",
        f"chebfun_nd.translated.{sname}",
        "chebfun_target.prefs",
    ):
        try:
            mod = importlib.import_module(mod_path)
            if hasattr(mod, sname):
                return getattr(mod, sname)
        except Exception:
            pass
    # Fallback: check if it is a known method on chebfun (e.g. trigcoeffs/chebcoeffs)
    try:
        cb_mod = importlib.import_module("chebfun_target.translated.chebfun._class")
        cb_cls = getattr(cb_mod, "chebfun", None)
        if cb_cls is not None and hasattr(cb_cls, sname):
            def _bound_dispatch(*args: Any, _name: str = sname) -> Any:
                return ml_dispatch(_name, *args)

            _bound_dispatch.__name__ = sname
            return _bound_dispatch
    except Exception:
        pass
    msg = f"str2func: unknown function {name!r}"
    raise MatlabError(msg, identifier="MATLAB:str2func:unknownFunction")


def _cmp_str_or_cell(a: Any, b: Any, pred: Callable[[str, str], bool]) -> NDArray[np.bool_]:
    a_cell = isinstance(a, list)
    b_cell = isinstance(b, list)
    if not a_cell and not b_cell:
        return np.array([[pred(str(a), str(b))]], dtype=np.bool_)
    if a_cell and not b_cell:
        rows = a if (a and isinstance(a[0], list)) else [a]
        return np.array([[pred(str(el), str(b)) for el in row] for row in rows], dtype=np.bool_)
    if b_cell and not a_cell:
        rows = b if (b and isinstance(b[0], list)) else [b]
        return np.array([[pred(str(a), str(el)) for el in row] for row in rows], dtype=np.bool_)
    ra = a if (a and isinstance(a[0], list)) else [a]
    rb = b if (b and isinstance(b[0], list)) else [b]
    return np.array(
        [
            [pred(str(ea), str(eb)) for ea, eb in zip(row_a, row_b, strict=False)]
            for row_a, row_b in zip(ra, rb, strict=False)
        ],
        dtype=np.bool_,
    )


def strncmp(a: Any, b: Any, n: Any) -> NDArray[np.bool_]:
    k = ml_int(n)
    return _cmp_str_or_cell(a, b, lambda x, y: x[:k] == y[:k])


def strncmpi(a: Any, b: Any, n: Any) -> NDArray[np.bool_]:
    k = ml_int(n)
    return _cmp_str_or_cell(a, b, lambda x, y: x[:k].lower() == y[:k].lower())


def lower(s: Any) -> str:
    return str(s).lower()


def upper(s: Any) -> str:
    return str(s).upper()


def strrep(s: Any, old: Any, new: Any) -> Any:
    if isinstance(s, list):
        return [
            [strrep(el, old, new) for el in row] if isinstance(row, list) else strrep(row, old, new)
            for row in s
        ]
    return str(s).replace(str(old), str(new))


def str2double(s: Any) -> Any:
    if isinstance(s, list):
        rows = s if (s and isinstance(s[0], list)) else [s]
        if not rows or not rows[0]:
            return ml_empty()
        out = [[float(ml_scalar(str2double(el))) for el in row] for row in rows]
        return np.array(out, dtype=np.float64)
    text = str(s).strip()
    try:
        return ml_array(float(text))
    except ValueError:
        try:
            cval = complex(text.replace("i", "j").replace("I", "j"))
            return ml_array(cval)
        except ValueError:
            return ml_array(float("nan"))


def _compile_matlab_regex(pat: str, flags: int) -> re.Pattern[str]:
    """Compile a MATLAB regex pattern, escaping unbalanced literal parens like ``diff(``."""
    try:
        return re.compile(pat, flags)
    except re.error:
        # MATLAB treats unmatched '(' or ')' as literal characters in regexp/regexprep.
        chars = list(pat)
        open_stack: list[int] = []
        escape_indices: set[int] = set()
        i = 0
        while i < len(chars):
            if chars[i] == "\\":
                i += 2
                continue
            if chars[i] == "(":
                open_stack.append(i)
            elif chars[i] == ")":
                if open_stack:
                    open_stack.pop()
                else:
                    escape_indices.add(i)
            i += 1
        escape_indices.update(open_stack)
        fixed = "".join(f"\\{ch}" if idx in escape_indices else ch for idx, ch in enumerate(chars))
        return re.compile(fixed, flags)


def regexp(text: Any, expr: Any, *args: Any) -> Any:
    """MATLAB ``regexp(str, expression, ...)`` supporting 'match', 'once', 'tokens', 'split'."""
    if isinstance(text, list):
        rows = text if (text and isinstance(text[0], list)) else [text]
        return [[regexp(el, expr, *args) for el in row] for row in rows]
    s = str(text)
    pat = str(expr)
    opts = {str(a).lower() for a in args}
    flags = re.IGNORECASE if "ignorecase" in opts else 0
    once = "once" in opts
    compiled = _compile_matlab_regex(pat, flags)

    if "split" in opts:
        parts = compiled.split(s, maxsplit=(1 if once else 0))
        return [parts] if parts else []

    if "tokens" in opts:
        if once:
            m = compiled.search(s)
            return [list(m.groups())] if m else []
        toks = [[list(m.groups()) for m in compiled.finditer(s)]]
        return toks if toks[0] else []

    if "match" in opts:
        if once:
            m = compiled.search(s)
            return m.group(0) if m else ""
        matches = [m.group(0) for m in compiled.finditer(s)]
        return [matches] if matches else []

    # Default: return 1-based start indices
    if once:
        m = compiled.search(s)
        return ml_array(float(m.start() + 1)) if m else ml_empty()
    starts = [float(m.start() + 1) for m in compiled.finditer(s)]
    return np.array([starts], dtype=np.float64) if starts else ml_empty()


def _flatten_cell_strs(val: Any) -> list[str]:
    if isinstance(val, list):
        out: list[str] = []
        for item in val:
            if isinstance(item, list):
                out.extend(_flatten_cell_strs(item))
            else:
                out.append(str(item))
        return out
    return [str(val)]


def regexprep(text: Any, expr: Any, rep: Any, *args: Any) -> Any:
    if isinstance(text, list):
        rows = text if (text and isinstance(text[0], list)) else [text]
        return [[regexprep(el, expr, rep, *args) for el in row] for row in rows]
    opts = {str(a).lower() for a in args}
    flags = re.IGNORECASE if "ignorecase" in opts else 0
    count = 1 if "once" in opts else 0
    s = str(text)
    if isinstance(expr, list):
        pats = _flatten_cell_strs(expr)
        reps = _flatten_cell_strs(rep) if isinstance(rep, list) else [str(rep)] * len(pats)
        if len(reps) == 1 and len(pats) > 1:
            reps = reps * len(pats)
        for p, r in zip(pats, reps, strict=False):
            s = _compile_matlab_regex(p, flags).sub(r, s, count=count)
        return s
    return _compile_matlab_regex(str(expr), flags).sub(str(rep), s, count=count)


def strcat(*args: Any) -> str:
    return "".join(str(a) for a in args)


def rats(x: Any, strlen: Any = 13) -> str:
    """MATLAB ``rats(X, strlen)`` rational fraction string approximation."""
    from fractions import Fraction

    width = max(1, ml_int(strlen))
    val = float(np.real(ml_scalar(x)))
    if not np.isfinite(val):
        s = str(val)
    elif val == 0.0:
        s = "0"
    else:
        max_den = max(10, int(10 ** max(1, width // 2)))
        frac = Fraction(val).limit_denominator(max_den)
        s = f"{frac.numerator}" if frac.denominator == 1 else f"{frac.numerator}/{frac.denominator}"
    return s.center(width)


def num2str(x: Any, *_args: Any) -> str:
    if isinstance(x, str):
        return x
    a = ml_array(x)
    if a.size == 1:
        s = ml_scalar(a)
        if isinstance(s, str):
            return s
        return f"{s:g}"
    return str(a)


def int2str(x: Any) -> str:
    return str(ml_int(x))


def strtrim(s: Any) -> Any:
    if isinstance(s, np.ndarray) and s.dtype.kind in ("U", "S"):
        if s.size == 1:
            return str(s.flat[0]).strip()
        return np.vectorize(lambda x: str(x).strip())(s)
    if isinstance(s, list):
        return [
            [strtrim(el) for el in row] if isinstance(row, list) else strtrim(row)
            for row in s
        ]
    return str(s).strip()


def strsplit(s: Any, delim: Any = None) -> list[list[str]]:
    parts = str(s).split(None if delim is None else str(delim))
    return [parts]


def strjoin(c: Any, delim: str = " ") -> str:
    flat = [str(v) for row in (c if c and isinstance(c[0], list) else [c]) for v in row]
    return str(delim).join(flat)


def char(x: Any) -> str:
    if isinstance(x, str):
        return x
    a = ml_array(x).ravel(order="F")
    return "".join(chr(int(v)) for v in a)


def string(x: Any) -> str:
    return str(x)


def single(x: Any) -> NDArray[Any]:
    a = ml_array(x)
    return a.astype(np.complex64 if np.iscomplexobj(a) else np.float32)


def int8(x: Any) -> NDArray[np.int8]:
    return np.rint(ml_array(x)).astype(np.int8)


def int16(x: Any) -> NDArray[np.int16]:
    return np.rint(ml_array(x)).astype(np.int16)


def int32(x: Any) -> NDArray[np.int32]:
    return np.rint(ml_array(x)).astype(np.int32)


def int64(x: Any) -> NDArray[np.int64]:
    return np.rint(ml_array(x)).astype(np.int64)


def uint8(x: Any) -> NDArray[np.uint8]:
    return np.rint(ml_array(x)).astype(np.uint8)


def uint16(x: Any) -> NDArray[np.uint16]:
    return np.rint(ml_array(x)).astype(np.uint16)


def uint32(x: Any) -> NDArray[np.uint32]:
    return np.rint(ml_array(x)).astype(np.uint32)


def uint64(x: Any) -> NDArray[np.uint64]:
    return np.rint(ml_array(x)).astype(np.uint64)


def narginchk(min_args: Any, max_args: Any) -> None:
    return None


def nargoutchk(min_args: Any, max_args: Any) -> None:
    return None


def deal(*args: Any) -> Any:
    ok, res = _obj_dispatch("deal", args)
    if ok:
        return res
    req = nargout()
    if len(args) == 1 and req > 1:
        return tuple(args[0] for _ in range(req))
    return ml_return(*args)


def exist(name: Any, kind: Any = None) -> NDArray[np.float64]:
    import inspect
    import keyword

    import matlab_runtime_numpy as ml

    sname = str(name)
    skind = str(kind).lower() if kind is not None else ""
    frame = inspect.currentframe()
    caller = frame.f_back if frame is not None else None
    try:
        if not skind or skind == "var":
            if caller is not None:
                cand = f"{sname}_" if keyword.iskeyword(sname) or sname == "ml" else sname
                for key in (sname, cand):
                    if key in caller.f_locals:
                        val = caller.f_locals[key]
                        # _UNSET sentinel is a bare object() instance
                        if type(val) is not object:
                            return ml_array(1.0)
            if skind == "var":
                return ml_array(0.0)
        if not skind or skind in ("builtin", "file"):
            if hasattr(ml, sname):
                return ml_array(5.0)
            if caller is not None and sname in caller.f_globals:
                return ml_array(2.0)
        return ml_array(0.0)
    finally:
        del frame
        del caller


def mfilename(*_args: Any) -> str:
    return ""


class _CleanupGuard:
    def __init__(self, fn: Callable[[], Any]) -> None:
        self._fn = fn

    def __del__(self) -> None:
        try:
            self._fn()
        except Exception:
            pass


def onCleanup(fn: Callable[[], Any]) -> _CleanupGuard:
    return _CleanupGuard(fn)


# =========================================================================
# Elementary & Special Math Functions
# =========================================================================


def _elem_unary(x: Any, name: str, fn: Callable[[Any], Any], *extra: Any) -> Any:
    ok, res = _obj_dispatch(name, (x, *extra))
    if ok:
        return res
    cls = ml_object_class(x)
    if cls is not None and hasattr(cls, "compose"):
        return cls.compose(x, fn)
    return fn(ml_array(x))


def acos(x: Any, *extra: Any) -> Any:
    return _elem_unary(x, "acos", np.lib.scimath.arccos, *extra)


def asin(x: Any, *extra: Any) -> Any:
    return _elem_unary(x, "asin", np.lib.scimath.arcsin, *extra)


def atan(x: Any, *extra: Any) -> Any:
    return _elem_unary(x, "atan", np.arctan, *extra)


def atan2(y: Any, x: Any, *extra: Any) -> Any:
    ok, res = _obj_dispatch("atan2", (y, x, *extra))
    if ok:
        return res
    return np.asarray(np.arctan2(ml_array(y), ml_array(x)))


def sinh(x: Any, *extra: Any) -> Any:
    return _elem_unary(x, "sinh", np.sinh, *extra)


def cosh(x: Any, *extra: Any) -> Any:
    return _elem_unary(x, "cosh", np.cosh, *extra)


def tanh(x: Any, *extra: Any) -> Any:
    return _elem_unary(x, "tanh", np.tanh, *extra)


def asinh(x: Any, *extra: Any) -> Any:
    return _elem_unary(x, "asinh", np.arcsinh, *extra)


def _arccosh_complex(a: NDArray[Any]) -> NDArray[Any]:
    if not np.iscomplexobj(a) and bool(np.any(a < 1)):
        return np.asarray(np.arccosh(a.astype(np.complex128)))
    return np.asarray(np.arccosh(a))


def acosh(x: Any, *extra: Any) -> Any:
    return _elem_unary(x, "acosh", _arccosh_complex, *extra)


def atanh(x: Any, *extra: Any) -> Any:
    return _elem_unary(x, "atanh", np.lib.scimath.arctanh, *extra)


def sec(x: Any, *extra: Any) -> Any:
    return _elem_unary(x, "sec", lambda a: 1.0 / np.cos(a), *extra)


def csc(x: Any, *extra: Any) -> Any:
    return _elem_unary(x, "csc", lambda a: 1.0 / np.sin(a), *extra)


def cot(x: Any, *extra: Any) -> Any:
    return _elem_unary(x, "cot", lambda a: 1.0 / np.tan(a), *extra)


def sech(x: Any, *extra: Any) -> Any:
    return _elem_unary(x, "sech", lambda a: 1.0 / np.cosh(a), *extra)


def csch(x: Any, *extra: Any) -> Any:
    return _elem_unary(x, "csch", lambda a: 1.0 / np.sinh(a), *extra)


def coth(x: Any, *extra: Any) -> Any:
    return _elem_unary(x, "coth", lambda a: 1.0 / np.tanh(a), *extra)


def sind(x: Any, *extra: Any) -> Any:
    return _elem_unary(x, "sind", lambda a: np.sin((math.pi / 180.0) * a), *extra)


def cosd(x: Any, *extra: Any) -> Any:
    return _elem_unary(x, "cosd", lambda a: np.cos((math.pi / 180.0) * a), *extra)


def tand(x: Any, *extra: Any) -> Any:
    return _elem_unary(x, "tand", lambda a: np.tan((math.pi / 180.0) * a), *extra)


def secd(x: Any, *extra: Any) -> Any:
    return _elem_unary(x, "secd", lambda a: 1.0 / np.cos((math.pi / 180.0) * a), *extra)


def cscd(x: Any, *extra: Any) -> Any:
    return _elem_unary(x, "cscd", lambda a: 1.0 / np.sin((math.pi / 180.0) * a), *extra)


def cotd(x: Any, *extra: Any) -> Any:
    return _elem_unary(x, "cotd", lambda a: 1.0 / np.tan((math.pi / 180.0) * a), *extra)


def asec(x: Any, *extra: Any) -> Any:
    return _elem_unary(x, "asec", lambda a: np.lib.scimath.arccos(1.0 / a), *extra)


def acsc(x: Any, *extra: Any) -> Any:
    return _elem_unary(x, "acsc", lambda a: np.lib.scimath.arcsin(1.0 / a), *extra)


def acot(x: Any, *extra: Any) -> Any:
    return _elem_unary(x, "acot", lambda a: np.arctan(1.0 / a), *extra)


def asech(x: Any, *extra: Any) -> Any:
    return _elem_unary(x, "asech", lambda a: _arccosh_complex(1.0 / a), *extra)


def acsch(x: Any, *extra: Any) -> Any:
    return _elem_unary(x, "acsch", lambda a: np.arcsinh(1.0 / a), *extra)


def acoth(x: Any, *extra: Any) -> Any:
    return _elem_unary(x, "acoth", lambda a: np.lib.scimath.arctanh(1.0 / a), *extra)


def asind(x: Any, *extra: Any) -> Any:
    return _elem_unary(x, "asind", lambda a: (180.0 / math.pi) * np.lib.scimath.arcsin(a), *extra)


def acosd(x: Any, *extra: Any) -> Any:
    return _elem_unary(x, "acosd", lambda a: (180.0 / math.pi) * np.lib.scimath.arccos(a), *extra)


def atand(x: Any, *extra: Any) -> Any:
    return _elem_unary(x, "atand", lambda a: (180.0 / math.pi) * np.arctan(a), *extra)


def asecd(x: Any, *extra: Any) -> Any:
    return _elem_unary(
        x, "asecd", lambda a: (180.0 / math.pi) * np.lib.scimath.arccos(1.0 / a), *extra
    )


def acscd(x: Any, *extra: Any) -> Any:
    return _elem_unary(
        x, "acscd", lambda a: (180.0 / math.pi) * np.lib.scimath.arcsin(1.0 / a), *extra
    )


def acotd(x: Any, *extra: Any) -> Any:
    return _elem_unary(x, "acotd", lambda a: (180.0 / math.pi) * np.arctan(1.0 / a), *extra)


def angle(x: Any, *extra: Any) -> Any:
    return _elem_unary(x, "angle", np.angle, *extra)


def hypot(a: Any, b: Any, *extra: Any) -> Any:
    ok, res = _obj_dispatch("hypot", (a, b, *extra))
    if ok:
        return res
    return np.asarray(np.hypot(ml_array(a), ml_array(b)))


def expm1(x: Any, *extra: Any) -> Any:
    return _elem_unary(x, "expm1", np.expm1, *extra)


def log1p(x: Any, *extra: Any) -> Any:
    return _elem_unary(x, "log1p", np.log1p, *extra)


def nextpow2(x: Any, *extra: Any) -> Any:
    ok, res = _obj_dispatch("nextpow2", (x, *extra))
    if ok:
        return res
    a = np.abs(ml_array(x))
    out = np.zeros_like(a, dtype=np.float64)
    mask = a > 0
    if np.any(mask):
        out[mask] = np.ceil(np.log2(a[mask]))
    return out


def pow2(*args: Any) -> Any:
    ok, res = _obj_dispatch("pow2", args)
    if ok:
        return res
    if len(args) == 1:
        return np.asarray(np.power(2.0, ml_array(args[0])))
    return np.asarray(ml_array(args[0]) * np.power(2.0, ml_array(args[1])))


def nthroot(x: Any, n: Any, *extra: Any) -> Any:
    ok, res = _obj_dispatch("nthroot", (x, n, *extra))
    if ok:
        return res
    a = ml_array(x)
    nn = ml_array(n)
    return np.asarray(np.sign(a) * np.power(np.abs(a), 1.0 / nn))


def unwrap(p: Any, cutoff: Any = None, dim: Any = None) -> Any:
    args = tuple(a for a in (p, cutoff, dim) if a is not None)
    ok, res = _obj_dispatch("unwrap", args)
    if ok:
        return res
    a = ml_array(p)
    discont = float(ml_scalar(cutoff)) if cutoff is not None else math.pi
    axis = ml_int(dim) - 1 if dim is not None else (0 if a.shape[0] > 1 else 1)
    return np.asarray(np.unwrap(a, discont=discont, axis=axis))


def complex_(a: Any, b: Any = None) -> Any:
    ok, res = _obj_dispatch("complex", (a,) if b is None else (a, b))
    if ok:
        return res
    aa = ml_array(a)
    if b is None:
        return aa.astype(np.complex128)
    bb = ml_array(b)
    return (aa + 1j * bb).astype(np.complex128)


def besselj(nu: Any, z: Any, *extra: Any) -> Any:
    ok, res = _obj_dispatch("besselj", (nu, z, *extra))
    if ok:
        return res
    return np.asarray(sp_special.jv(ml_array(nu), ml_array(z)))


def bessely(nu: Any, z: Any, *extra: Any) -> Any:
    ok, res = _obj_dispatch("bessely", (nu, z, *extra))
    if ok:
        return res
    return np.asarray(sp_special.yv(ml_array(nu), ml_array(z)))


def besseli(nu: Any, z: Any, *extra: Any) -> Any:
    ok, res = _obj_dispatch("besseli", (nu, z, *extra))
    if ok:
        return res
    return np.asarray(sp_special.iv(ml_array(nu), ml_array(z)))


def besselk(nu: Any, z: Any, *extra: Any) -> Any:
    ok, res = _obj_dispatch("besselk", (nu, z, *extra))
    if ok:
        return res
    return np.asarray(sp_special.kv(ml_array(nu), ml_array(z)))


def besselh(nu: Any, k: Any, z: Any = None, *extra: Any) -> Any:
    args = (nu, k) if z is None else (nu, k, z, *extra)
    ok, res = _obj_dispatch("besselh", args)
    if ok:
        return res
    if z is None:
        return np.asarray(sp_special.hankel1(ml_array(nu), ml_array(k)))
    kind = ml_int(k)
    fn = sp_special.hankel1 if kind == 1 else sp_special.hankel2
    return np.asarray(fn(ml_array(nu), ml_array(z)))


def airy(*args: Any) -> Any:
    """MATLAB ``airy(z)`` or ``airy(k, z)`` (k=0 Ai, 1 Ai', 2 Bi, 3 Bi')."""
    ok, res = _obj_dispatch("airy", args)
    if ok:
        return res
    if len(args) == 1:
        k, z = 0, ml_array(args[0])
    else:
        k, z = ml_int(args[0]), ml_array(args[1])
    ai, aip, bi, bip = sp_special.airy(z)
    table = (ai, aip, bi, bip)
    return np.asarray(table[k])


def factorial(n: Any) -> NDArray[np.float64]:
    """MATLAB ``factorial(N)``."""
    return np.asarray(sp_special.factorial(ml_array(n), exact=False), dtype=np.float64)


def gamma(x: Any, *extra: Any) -> Any:
    return _elem_unary(x, "gamma", sp_special.gamma, *extra)


def gammaln(x: Any, *extra: Any) -> Any:
    return _elem_unary(x, "gammaln", sp_special.gammaln, *extra)


def erf(x: Any, *extra: Any) -> Any:
    return _elem_unary(x, "erf", sp_special.erf, *extra)


def erfc(x: Any, *extra: Any) -> Any:
    return _elem_unary(x, "erfc", sp_special.erfc, *extra)


def erfcx(x: Any, *extra: Any) -> Any:
    return _elem_unary(x, "erfcx", sp_special.erfcx, *extra)


def erfinv(x: Any, *extra: Any) -> Any:
    return _elem_unary(x, "erfinv", sp_special.erfinv, *extra)


def erfcinv(x: Any, *extra: Any) -> Any:
    return _elem_unary(x, "erfcinv", sp_special.erfcinv, *extra)


def beta(a: Any, b: Any) -> NDArray[Any]:
    return np.asarray(sp_special.beta(ml_array(a), ml_array(b)))


def betaln(a: Any, b: Any) -> NDArray[Any]:
    return np.asarray(sp_special.betaln(ml_array(a), ml_array(b)))


def psi(x: Any) -> Any:
    return _elem_unary(x, "psi", sp_special.psi)


# =========================================================================
# Array, Cell & Set Utilities
# =========================================================================


def _is_cell(x: Any) -> bool:
    return isinstance(x, list)


def cellfun(fn: Any, *args: Any) -> Any:
    """MATLAB ``cellfun(func, C, ..., 'UniformOutput', true/false)``."""
    ok, res = _obj_dispatch("cellfun", (fn, *args))
    if ok:
        return res
    uniform = True
    cell_args: list[Any] = []
    i = 0
    while i < len(args):
        if (
            isinstance(args[i], str)
            and args[i].lower().startswith("uniform")
            and i + 1 < len(args)
        ):
            uniform = bool(ml_scalar(args[i + 1]))
            i += 2
        else:
            cell_args.append(args[i])
            i += 1

    if isinstance(fn, str):
        import matlab_runtime_numpy as ml

        low_fn = fn.lower()
        if low_fn == "isclass" and len(cell_args) >= 2:
            target_cls = str(cell_args[1])
            c0 = cell_args[0]
            rows_2d = c0 if (c0 and isinstance(c0[0], list)) else [c0]
            res_rows = [[bool(ml.isa(el, target_cls)[0, 0]) for el in row] for row in rows_2d]
            if not uniform:
                return [[np.array([[v]], dtype=np.bool_) for v in row] for row in res_rows]
            return np.array(res_rows, dtype=np.bool_)
        if low_fn == "size" and len(cell_args) >= 2:
            dim_arg = cell_args[1]
            c0 = cell_args[0]
            rows_2d = c0 if (c0 and isinstance(c0[0], list)) else [c0]
            res_rows_f = [[float(ml_scalar(ml.size(el, dim_arg))) for el in row] for row in rows_2d]
            if not uniform:
                return [[ml_array(v) for v in row] for row in res_rows_f]
            return np.array(res_rows_f, dtype=np.float64)
        fn_map: dict[str, Callable[..., Any]] = {
            "isempty": ml.isempty,
            "islogical": ml.islogical,
            "isreal": ml.isreal,
            "length": ml.length,
            "ndims": ml.ndims,
            "prodofsize": ml.numel,
            "size": ml.size,
        }
        fn_callable = fn_map.get(low_fn, getattr(ml, fn))
    else:
        fn_callable = fn

    c0 = cell_args[0]
    if isinstance(c0, np.ndarray):
        c0 = c0.tolist()
    rows_2d = c0 if (isinstance(c0, list) and len(c0) > 0 and isinstance(c0[0], list)) else [c0]
    nrows = len(rows_2d)
    ncols = len(rows_2d[0]) if nrows and isinstance(rows_2d[0], list) else (1 if nrows else 0)

    nout = max(1, nargout())
    if nrows == 0 or ncols == 0:
        empty_val: Any = [] if not uniform else ml_empty()
        if nout == 1:
            return empty_val
        return ml_return(*(empty_val for _ in range(nout)))

    norm_cells: list[list[list[Any]]] = []
    for ca in cell_args:
        ca_list = ca.tolist() if isinstance(ca, np.ndarray) else ca
        if isinstance(ca_list, list) and len(ca_list) > 0 and isinstance(ca_list[0], list):
            norm_cells.append(ca_list)
        elif isinstance(ca_list, list):
            norm_cells.append([ca_list])
        else:
            norm_cells.append([[ca_list]])

    out_buckets: list[list[list[Any]]] = [[] for _ in range(nout)]
    for r in range(nrows):
        row_buckets: list[list[Any]] = [[] for _ in range(nout)]
        for c in range(ncols):
            elem_args = [nc[r][c] for nc in norm_cells]
            with nargout_context(nout):
                res_el = fn_callable(*elem_args)
            if nout == 1:
                row_buckets[0].append(res_el)
            else:
                tup = res_el if isinstance(res_el, tuple) else (res_el,)
                for k in range(nout):
                    row_buckets[k].append(tup[k] if k < len(tup) else ml_empty())
        for k in range(nout):
            out_buckets[k].append(row_buckets[k])

    def _pack(grid: list[list[Any]]) -> Any:
        if not uniform:
            return grid
        return np.array([[ml_scalar(v) for v in row] for row in grid])

    if nout == 1:
        return _pack(out_buckets[0])
    return ml_return(*(_pack(b) for b in out_buckets))


def arrayfun(fn: Callable[..., Any], *args: Any) -> Any:
    """MATLAB ``arrayfun(func, A, ..., 'UniformOutput', true/false)``."""
    uniform = True
    arr_args: list[NDArray[Any]] = []
    i = 0
    while i < len(args):
        if (
            isinstance(args[i], str)
            and args[i].lower().startswith("uniform")
            and i + 1 < len(args)
        ):
            uniform = bool(ml_scalar(args[i + 1]))
            i += 2
        else:
            arr_args.append(ml_array(args[i]))
            i += 1
    shape = arr_args[0].shape
    nrows, ncols = shape[0], shape[1]
    out_rows: list[list[Any]] = []
    for r in range(nrows):
        out_row: list[Any] = []
        for c in range(ncols):
            elem_args = [
                a[r, c]
                if isinstance(a[r, c], (MatlabStruct, MatlabObject))
                else ml_array(a[r, c])
                for a in arr_args
            ]
            out_row.append(fn(*elem_args))
        out_rows.append(out_row)
    if not uniform:
        return out_rows
    return np.array([[ml_scalar(v) for v in row] for row in out_rows])


def cat(dim: Any, *arrays: Any) -> Any:
    d = ml_int(dim) - 1
    if d == 0:
        owner = ml_find_method_owner("vertcat", arrays)
        if owner is not None:
            cls, attr = owner
            return getattr(cls, attr)(*arrays)
    elif d == 1:
        owner = ml_find_method_owner("horzcat", arrays)
        if owner is not None:
            cls, attr = owner
            return getattr(cls, attr)(*arrays)
    else:
        owner = ml_find_method_owner("cat", arrays)
        if owner is not None:
            cls, attr = owner
            return getattr(cls, attr)(dim, *arrays)
    arrs = [
        ml_array(a)
        for a in arrays
        if not (ml_array(a).size == 0 and ml_array(a).shape == (0, 0))
    ]
    if not arrs:
        return ml_empty()
    max_ndim = _py_builtins.max(d + 1, _py_builtins.max(a.ndim for a in arrs))
    padded = [a.reshape(a.shape + (1,) * (max_ndim - a.ndim)) for a in arrs]
    return _squeeze_trailing_singletons(np.concatenate(padded, axis=d))


def unique(a: Any, *opts: Any) -> Any:
    arr = ml_array(a)
    by_rows = any(isinstance(o, str) and o.lower() == "rows" for o in opts)
    stable = any(isinstance(o, str) and o.lower() == "stable" for o in opts)
    if by_rows:
        u, ia, ic = np.unique(arr, axis=0, return_index=True, return_inverse=True)
        if stable:
            order = np.argsort(ia)
            u = u[order]
            ia = ia[order]
        return ml_return(
            u,
            (ia + 1).astype(np.float64).reshape((-1, 1)),
            (ic + 1).astype(np.float64).reshape((-1, 1)),
        )
    flat = arr.ravel(order="F")
    u, ia, ic = np.unique(flat, return_index=True, return_inverse=True)
    if stable:
        order = np.argsort(ia)
        u = u[order]
        ia = ia[order]
    out_u = (
        u.reshape((1, u.size))
        if (arr.shape[0] == 1 and arr.shape[1] > 1)
        else u.reshape((u.size, 1))
    )
    return ml_return(
        out_u,
        (ia + 1).astype(np.float64).reshape((-1, 1)),
        (ic + 1).astype(np.float64).reshape((-1, 1)),
    )


def sortrows(a: Any, cols: Any = None) -> Any:
    arr = ml_array(a)
    if arr.shape[0] == 0:
        return ml_return(arr.copy(), np.empty((0, 1), dtype=np.float64))
    if cols is None:
        col_list = list(range(arr.shape[1]))
        signs = [1] * arr.shape[1]
    else:
        c_arr = ml_array(cols).ravel(order="F")
        col_list = [abs(ml_int(c)) - 1 for c in c_arr]
        signs = [1 if ml_int(c) >= 0 else -1 for c in c_arr]
    keys = [signs[i] * arr[:, col_list[i]] for i in reversed(range(len(col_list)))]
    idx = np.lexsort(keys)
    return ml_return(arr[idx, :].copy(), (idx + 1).astype(np.float64).reshape((-1, 1)))


def intersect(a: Any, b: Any, *_opts: Any) -> Any:
    fa, fb = ml_array(a).ravel(order="F"), ml_array(b).ravel(order="F")
    c, ia, ib = np.intersect1d(fa, fb, return_indices=True)
    return ml_return(
        c.reshape((-1, 1)),
        (ia + 1).astype(np.float64).reshape((-1, 1)),
        (ib + 1).astype(np.float64).reshape((-1, 1)),
    )


def ismember(a: Any, b: Any, *_opts: Any) -> Any:
    aa, fb = ml_array(a), ml_array(b).ravel(order="F")
    mask = np.isin(aa, fb)
    if nargout() <= 1:
        return np.asarray(mask, dtype=np.bool_)
    loc = np.zeros(aa.shape, dtype=np.float64)
    val_to_idx: dict[Any, int] = {}
    for idx_i, val in enumerate(fb):
        val_to_idx.setdefault(val, idx_i + 1)
    it = np.nditer(aa, flags=["multi_index"])
    while not it.finished:
        loc[it.multi_index] = float(val_to_idx.get(it[0].item(), 0))
        it.iternext()
    return ml_return(np.asarray(mask, dtype=np.bool_), loc)


def setdiff(a: Any, b: Any, *_opts: Any) -> Any:
    aa = ml_array(a)
    fa, fb = aa.ravel(order="F"), ml_array(b).ravel(order="F")
    c = np.setdiff1d(fa, fb)
    if nargout() <= 1:
        if aa.shape[0] == 1 and aa.shape[1] != 1:
            return c.reshape((1, c.size))
        return c.reshape((c.size, 1))
    val_to_first: dict[Any, int] = {}
    for idx_i, val in enumerate(fa):
        val_to_first.setdefault(val.item() if isinstance(val, np.generic) else val, idx_i + 1)
    ia = np.array(
        [val_to_first[v.item() if isinstance(v, np.generic) else v] for v in c],
        dtype=np.float64,
    ).reshape((c.size, 1))
    out_c = (
        c.reshape((1, c.size))
        if (aa.shape[0] == 1 and aa.shape[1] != 1)
        else c.reshape((c.size, 1))
    )
    return ml_return(out_c, ia)


def union(a: Any, b: Any, *_opts: Any) -> Any:
    aa, bb = ml_array(a), ml_array(b)
    fa, fb = aa.ravel(order="F"), bb.ravel(order="F")
    c = np.union1d(fa, fb)
    out_c = (
        c.reshape((1, c.size))
        if (aa.shape[0] == 1 and bb.shape[0] == 1)
        else c.reshape((c.size, 1))
    )
    if nargout() <= 1:
        return out_c
    c_set = set(c.tolist())
    fa_set = set(fa.tolist())
    ia = np.array([i + 1 for i, v in enumerate(fa) if v in c_set], dtype=np.float64).reshape(
        (-1, 1)
    )
    ib = np.array(
        [i + 1 for i, v in enumerate(fb) if v in c_set and v not in fa_set], dtype=np.float64
    ).reshape((-1, 1))
    return ml_return(out_c, ia, ib)


def accumarray(
    subs: Any,
    val: Any,
    sz: Any = None,
    fun: Callable[[Any], Any] | None = None,
) -> NDArray[Any]:
    s = ml_array(subs)
    if s.ndim == 2 and s.shape[1] == 1:
        idx = np.rint(s.ravel(order="F")).astype(np.intp) - 1
        n = ml_int(sz) if sz is not None else (int(idx.max()) + 1 if idx.size else 0)
        v = ml_array(val).ravel(order="F")
        if v.size == 1:
            v = np.full(idx.size, v[0])
        if fun is None:
            out = np.zeros((n, 1), dtype=v.dtype)
            np.add.at(out[:, 0], idx, v)
            return out
        groups: list[list[Any]] = [[] for _ in range(n)]
        for i, v_i in zip(idx, v, strict=True):
            groups[int(i)].append(v_i)
        res = [ml_scalar(fun(ml_array(g).reshape((-1, 1)))) if g else 0.0 for g in groups]
        return np.array(res, dtype=np.float64).reshape((n, 1))
    # 2D subscripts
    r_idx = np.rint(s[:, 0]).astype(np.intp) - 1
    c_idx = np.rint(s[:, 1]).astype(np.intp) - 1
    if sz is not None:
        sz_a = ml_array(sz).ravel(order="F")
        nr, nc = ml_int(sz_a[0]), ml_int(sz_a[1])
    else:
        nr = int(r_idx.max()) + 1 if r_idx.size else 0
        nc = int(c_idx.max()) + 1 if c_idx.size else 0
    v = ml_array(val).ravel(order="F")
    if v.size == 1:
        v = np.full(r_idx.size, v[0])
    out = np.zeros((nr, nc), dtype=v.dtype)
    np.add.at(out, (r_idx, c_idx), v)
    return out


def sub2ind(sz: Any, *subs: Any) -> NDArray[np.float64]:
    raw_dims = [ml_int(d) for d in ml_array(sz).ravel(order="F")]
    n_subs = len(subs)
    if n_subs == 0:
        return ml_empty()
    if len(raw_dims) < n_subs:
        dims = tuple(raw_dims + [1] * (n_subs - len(raw_dims)))
    elif len(raw_dims) > n_subs:
        tail = 1
        for d in raw_dims[n_subs - 1 :]:
            tail *= d
        dims = tuple(raw_dims[: n_subs - 1] + [tail])
    else:
        dims = tuple(raw_dims)
    idx_arrays = [np.rint(ml_array(s)).astype(np.intp) - 1 for s in subs]
    lin = np.ravel_multi_index(tuple(idx_arrays), dims, order="F") + 1
    return ml_array(lin.astype(np.float64))


def ind2sub(sz: Any, ind: Any) -> Any:
    raw_dims = [ml_int(d) for d in ml_array(sz).ravel(order="F")]
    req = _py_builtins.max(1, nargout())
    if len(raw_dims) < req:
        eff_dims = tuple(raw_dims + [1] * (req - len(raw_dims)))
    elif len(raw_dims) > req:
        tail = 1
        for d in raw_dims[req - 1 :]:
            tail *= d
        eff_dims = tuple(raw_dims[: req - 1] + [tail])
    else:
        eff_dims = tuple(raw_dims)
    lin = np.rint(ml_array(ind)).astype(np.intp) - 1
    subs = np.unravel_index(lin, eff_dims, order="F")
    outs = tuple(ml_array((np.asarray(s) + 1).astype(np.float64)) for s in subs)
    return ml_return(*outs)


def ndgrid(*vecs: Any) -> Any:
    arrs = [ml_array(v).ravel(order="F") for v in vecs]
    if len(arrs) == 1:
        n_out = _py_builtins.max(2, nargout())
        arrs = [arrs[0]] * n_out
    grids = np.meshgrid(*arrs, indexing="ij")
    return ml_return(*(ml_array(g) for g in grids))


def meshgrid(*vecs: Any) -> Any:
    arrs = [ml_array(v).ravel(order="F") for v in vecs]
    if len(arrs) == 1:
        n_out = _py_builtins.max(2, nargout())
        arrs = [arrs[0]] * n_out
    grids = np.meshgrid(*arrs, indexing="xy")
    return ml_return(*(ml_array(g) for g in grids))


def blkdiag(*mats: Any) -> Any:
    if any(sp_sparse.issparse(m) for m in mats):
        return sp_sparse.block_diag(mats, format="csc")
    arrs = [ml_array(m) for m in mats if ml_array(m).size > 0]
    if not arrs:
        return ml_empty()
    return np.asarray(sp_linalg.block_diag(*arrs))


def diag(v: Any, *args: Any) -> Any:
    ok, res = _obj_dispatch("diag", (v, *args))
    if ok:
        return res
    k = args[0] if args else 0
    kk = ml_int(k)
    if sp_sparse.issparse(v):
        if v.shape[0] == 1 or v.shape[1] == 1:
            vec = v.toarray().ravel(order="F")
            return sp_sparse.diags(vec, offsets=kk, format="csc")
        d = v.diagonal(k=kk)
        return sp_sparse.csc_matrix(d.reshape((-1, 1)))
    a = ml_array(v)
    if a.shape[0] == 1 or a.shape[1] == 1:
        return np.diag(a.ravel(order="F"), k=kk)
    d = np.diag(a, k=kk)
    return d.reshape((-1, 1))


def triu(a: Any, k: Any = 0) -> Any:
    kk = ml_int(k)
    if sp_sparse.issparse(a):
        return sp_sparse.triu(a, k=kk, format="csc")
    return np.triu(ml_array(a), k=kk)


def tril(a: Any, k: Any = 0) -> Any:
    kk = ml_int(k)
    if sp_sparse.issparse(a):
        return sp_sparse.tril(a, k=kk, format="csc")
    return np.tril(ml_array(a), k=kk)


def toeplitz(c: Any, r: Any = None) -> NDArray[Any]:
    cc = ml_array(c).ravel(order="F")
    if r is None:
        # MATLAB 1-arg toeplitz(r): first row is r, first column is [r(1); conj(r(2:end))].
        # (SciPy's 1-arg toeplitz(c) uses c as first column and conj(c) as first row — opposite!)
        if cc.size == 0:
            return ml_empty()
        col = cc.copy()
        if np.iscomplexobj(col) and col.size > 1:
            col[1:] = col[1:].conj()
        return np.asarray(sp_linalg.toeplitz(col, cc))
    rr = ml_array(r).ravel(order="F")
    return np.asarray(sp_linalg.toeplitz(cc, rr))


def hankel(c: Any, r: Any = None) -> NDArray[Any]:
    cc = ml_array(c).ravel(order="F")
    if r is None:
        return np.asarray(sp_linalg.hankel(cc))
    rr = ml_array(r).ravel(order="F")
    return np.asarray(sp_linalg.hankel(cc, rr))


def pascal(n: Any, k: Any = 0) -> NDArray[np.float64]:
    """MATLAB ``pascal(n, k)`` Pascal matrix (k=0 sym, k=1 signed lower, k=2 cube root)."""
    nn = ml_int(n)
    kk = ml_int(k)
    if nn <= 0:
        return np.empty((0, 0), dtype=np.float64)
    if kk == 0:
        return np.asarray(sp_linalg.pascal(nn, kind="symmetric", exact=False), dtype=np.float64)
    low = np.asarray(sp_linalg.pascal(nn, kind="lower", exact=False), dtype=np.float64)
    signs = np.where((np.arange(nn) % 2) == 0, 1.0, -1.0)
    p1 = low * signs[np.newaxis, :]
    if kk == 1:
        return p1
    if kk == 2:
        p2 = np.rot90(p1, 3)
        if nn % 2 == 0:
            p2 = -p2
        return p2.copy()
    return p1


def circshift(a: Any, k: Any, dim: Any = None) -> Any:
    ok, res = _obj_dispatch("circshift", (a, k) if dim is None else (a, k, dim))
    if ok:
        return res
    arr = ml_array(a)
    if dim is not None:
        axis = ml_int(dim) - 1
        if axis >= arr.ndim:
            return arr.copy()
        return np.roll(arr, ml_int(k), axis=axis)
    k_arr = ml_array(k).ravel(order="F")
    if k_arr.size == 1:
        axis = 0 if arr.shape[0] > 1 else 1
        return np.roll(arr, ml_int(k_arr[0]), axis=axis)
    out = arr
    for axis_i, shift in enumerate(k_arr):
        if axis_i < out.ndim:
            out = np.roll(out, ml_int(shift), axis=axis_i)
    return out


def permute(a: Any, order: Any = None) -> Any:
    ok, res = _obj_dispatch("permute", (a,) if order is None else (a, order))
    if ok:
        return res
    if order is None:
        raise MatlabError("MATLAB:minrhs", "Not enough input arguments to permute.")
    arr = ml_array(a)
    axes = [ml_int(o) - 1 for o in ml_array(order).ravel(order="F")]
    while arr.ndim < len(axes):
        arr = arr[..., np.newaxis]
    return _squeeze_trailing_singletons(np.transpose(arr, axes=axes))


def ipermute(a: Any, order: Any) -> Any:
    ok, res = _obj_dispatch("ipermute", (a, order))
    if ok:
        return res
    axes = [ml_int(o) - 1 for o in ml_array(order).ravel(order="F")]
    inv_axes = [0] * len(axes)
    for i, ax in enumerate(axes):
        inv_axes[ax] = i + 1
    return permute(a, inv_axes)


def squeeze(a: Any) -> Any:
    ok, res = _obj_dispatch("squeeze", (a,))
    if ok:
        return res
    arr = ml_array(a)
    if arr.ndim <= 2:
        return arr
    kept = [s for s in arr.shape if s != 1]
    if len(kept) == 0:
        return arr.reshape((1, 1))
    if len(kept) == 1:
        return arr.reshape((kept[0], 1))
    return arr.reshape(tuple(kept))


def rot90(a: Any, k: Any = 1) -> NDArray[Any]:
    return np.rot90(ml_array(a), k=ml_int(k)).copy()


def shiftdim(a: Any, n: Any = None) -> Any:
    arr = ml_array(a)
    if n is not None:
        nn = ml_int(n)
        if nn > 0:
            shift = nn % arr.ndim
            axes = list(range(shift, arr.ndim)) + list(range(shift))
            return _squeeze_trailing_singletons(np.transpose(arr, axes))
        if nn < 0:
            return arr.reshape((1,) * (-nn) + arr.shape)
        return arr
    leading = 0
    for s in arr.shape:
        if s == 1:
            leading += 1
        else:
            break
    if leading == arr.ndim:
        return ml_return(arr, ml_array(0.0))
    rem = arr.shape[leading:]
    out: NDArray[Any] = arr.reshape((rem[0], 1)) if len(rem) == 1 else arr.reshape(rem)
    return ml_return(_squeeze_trailing_singletons(out), ml_array(float(leading)))


def cumprod(x: Any, *args: Any) -> Any:
    ok, res = _obj_dispatch("cumprod", (x, *args))
    if ok:
        return res
    dim = args[0] if args else None
    a = ml_array(x)
    axis = ml_int(dim) - 1 if dim is not None else (0 if a.shape[0] > 1 else 1)
    return np.asarray(np.cumprod(a, axis=axis))


def median(x: Any, *args: Any) -> Any:
    ok, res = _obj_dispatch("median", (x, *args))
    if ok:
        return res
    dim = args[0] if args else None
    a = ml_array(x)
    axis = ml_int(dim) - 1 if dim is not None else (0 if a.shape[0] > 1 else 1)
    return ml_array(np.median(a, axis=axis, keepdims=True))


def std(x: Any, *args: Any) -> Any:
    ok, res = _obj_dispatch("std", (x, *args))
    if ok:
        return res
    w = args[0] if len(args) >= 1 else 0
    dim = args[1] if len(args) >= 2 else None
    a = ml_array(x)
    ddof = 0 if ml_int(w) == 1 else 1
    axis = ml_int(dim) - 1 if dim is not None else (0 if a.shape[0] > 1 else 1)
    return ml_array(np.std(a, axis=axis, ddof=ddof, keepdims=True))


def var(x: Any, *args: Any) -> Any:
    ok, res = _obj_dispatch("var", (x, *args))
    if ok:
        return res
    w = args[0] if len(args) >= 1 else 0
    dim = args[1] if len(args) >= 2 else None
    a = ml_array(x)
    ddof = 0 if ml_int(w) == 1 else 1
    axis = ml_int(dim) - 1 if dim is not None else (0 if a.shape[0] > 1 else 1)
    return ml_array(np.var(a, axis=axis, ddof=ddof, keepdims=True))


def vecnorm(x: Any, p: Any = 2, dim: Any = None) -> NDArray[np.float64]:
    """MATLAB ``vecnorm(A, p, dim)``."""
    a = ml_array(x)
    axis = ml_int(dim) - 1 if dim is not None else (0 if a.shape[0] > 1 else 1)
    ord_val = float(ml_scalar(p)) if p is not None and ml_array(p).size > 0 else 2.0
    return np.asarray(np.linalg.norm(a, ord=ord_val, axis=axis, keepdims=True), dtype=np.float64)


def xor(a: Any, b: Any) -> Any:
    """MATLAB elementwise logical exclusive-OR ``xor(A, B)``."""
    ok, res = _obj_dispatch("xor", (a, b))
    if ok:
        return res
    return np.asarray(np.logical_xor(ml_array(a) != 0, ml_array(b) != 0), dtype=np.bool_)


def str2num(s: Any) -> Any:
    """MATLAB ``[X, status] = str2num(S)`` numeric parser."""
    text = str(s).strip()
    if not text:
        out = ml_empty()
        return ml_return(out, np.array([[False]], dtype=np.bool_)) if nargout() > 1 else out
    if text.startswith("[") and text.endswith("]"):
        text = text[1:-1].strip()
    try:
        rows: list[list[float | complex]] = []
        for row_str in text.split(";"):
            row_str = row_str.strip()
            if not row_str:
                continue
            tokens = row_str.replace(",", " ").split()
            vals: list[float | complex] = []
            for tok in tokens:
                t_norm = tok.replace("i", "j") if tok.endswith("i") else tok
                try:
                    vals.append(float(t_norm))
                except ValueError:
                    vals.append(complex(t_norm))
            rows.append(vals)
        arr = np.array(rows)
        return ml_return(arr, np.array([[True]], dtype=np.bool_)) if nargout() > 1 else arr
    except Exception:
        # Handle constant expressions like 'pi', '2*pi', 'eps' (when no free variables exist)
        if not symvar(text):
            try:
                val = ml_array(inline(text)())
                if val.size > 0:
                    ok_flag = np.array([[True]], dtype=np.bool_)
                    return ml_return(val, ok_flag) if nargout() > 1 else val
            except Exception:
                pass
        out = ml_empty()
        return ml_return(out, np.array([[False]], dtype=np.bool_)) if nargout() > 1 else out


def strfind(text: Any, pattern: Any) -> Any:
    """MATLAB ``strfind(s, pat)`` returning 1-based start indices (or cell array for cell input)."""
    pat = str(pattern)

    def _find_one(s_val: Any) -> NDArray[np.float64]:
        s = str(s_val)
        if not pat:
            return np.empty((1, 0), dtype=np.float64)
        hits: list[float] = []
        start = 0
        while True:
            pos = s.find(pat, start)
            if pos == -1:
                break
            hits.append(float(pos + 1))
            start = pos + 1
        if not hits:
            return np.empty((1, 0), dtype=np.float64)
        return np.array([hits], dtype=np.float64)

    if isinstance(text, list):
        rows = text if (text and isinstance(text[0], list)) else [text]
        return [[_find_one(el) for el in row] for row in rows]
    return _find_one(text)


_VEC_OP_MAP: dict[str, str] = {
    "ml_mtimes": "ml_times",
    "ml_mpower": "ml_power",
    "ml_mrdivide": "ml_rdivide",
    "ml_mldivide": "ml_ldivide",
}


def _rewrite_code_for_vectorize(code: Any) -> tuple[Any, bool]:
    """Recursively replace matrix-op calls with elementwise ops in a Python code object."""
    import types

    changed = False
    new_names = tuple(_VEC_OP_MAP.get(n, n) for n in code.co_names)
    if new_names != code.co_names:
        changed = True
    new_consts_list = list(code.co_consts)
    for idx, c in enumerate(new_consts_list):
        if isinstance(c, types.CodeType):
            sub_code, sub_changed = _rewrite_code_for_vectorize(c)
            if sub_changed:
                new_consts_list[idx] = sub_code
                changed = True
    if not changed:
        return code, False
    return code.replace(co_names=new_names, co_consts=tuple(new_consts_list)), True


def _vectorize_callable(fn: Any) -> tuple[Any, bool]:
    """Return ``(vectorized_fn, changed)`` for a Python lambda or ``inline`` function."""
    import types

    if hasattr(fn, "_get") and callable(fn._get):
        fn = fn._get()
    if hasattr(fn, "_matlab_inline_info"):
        src_str, params, captured = fn._matlab_inline_info
        vec_src = vectorize(src_str)
        if vec_src == src_str:
            return fn, False
        return inline(vec_src, *params, _extra_env=captured), True
    if isinstance(fn, types.FunctionType):
        new_code, changed = _rewrite_code_for_vectorize(fn.__code__)
        if not changed:
            return fn, False
        vec_fn = types.FunctionType(
            new_code,
            fn.__globals__,
            fn.__name__,
            fn.__defaults__,
            fn.__closure__,
        )
        return vec_fn, True
    return fn, False


def vectorize(expr: Any) -> Any:
    """MATLAB ``vectorize(expr)`` converts ``*``, ``/``, ``^`` to elementwise ops."""
    if callable(expr):
        vec_fn, changed = _vectorize_callable(expr)
        if not changed:
            return func2str(expr)
        return vec_fn
    if not isinstance(expr, str):
        return expr
    s = re.sub(r"(?<!\.)\*", ".*", expr)
    s = re.sub(r"(?<!\.)/", "./", s)
    s = re.sub(r"(?<!\.)\^", ".^", s)
    return s


_CALLER_ASSIGNIN_ENV: dict[tuple[int, Any], dict[str, Any]] = {}
_BASE_ASSIGNIN_ENV: dict[str, Any] = {}


def _frame_key(frame: Any) -> tuple[int, Any]:
    return (id(frame), frame.f_code)


def assignin(ws: Any, name: Any, val: Any) -> None:
    """MATLAB ``assignin('caller'|'base', name, val)``."""
    ws_str = str(ws).lower()
    var_name = str(name)
    if ws_str == "base":
        _BASE_ASSIGNIN_ENV[var_name] = val
        return
    # 'caller' assigns into the caller of the function that called assignin:
    # frame 0 = assignin, frame 1 = loadVariables, frame 2 = toRHS
    try:
        target_frame = sys._getframe(2)
    except ValueError:
        try:
            target_frame = sys._getframe(1)
        except ValueError:
            _BASE_ASSIGNIN_ENV[var_name] = val
            return
    _CALLER_ASSIGNIN_ENV.setdefault(_frame_key(target_frame), {})[var_name] = val


def _split_top_level(text: str, sep: str) -> list[str]:
    """Split *text* on *sep* at nesting depth 0 (ignoring inside ``()``, ``[]``, ``{}``)."""
    parts: list[str] = []
    cur: list[str] = []
    p_depth = b_depth = c_depth = 0
    for ch in text:
        if ch == "(":
            p_depth += 1
        elif ch == ")":
            p_depth -= 1
        elif ch == "[":
            b_depth += 1
        elif ch == "]":
            b_depth -= 1
        elif ch == "{":
            c_depth += 1
        elif ch == "}":
            c_depth -= 1
        if ch == sep and p_depth == 0 and b_depth == 0 and c_depth == 0:
            parts.append("".join(cur))
            cur = []
        else:
            cur.append(ch)
    parts.append("".join(cur))
    return parts


def _rewrite_colon_arg(arg: str) -> str:
    """Rewrite a MATLAB call/index arg with ``:`` into ``_ML_COLON`` / ``_ml_colon``."""
    s = arg.strip()
    if s == ":":
        return "_ML_COLON"
    colon_parts = _split_top_level(s, ":")
    if len(colon_parts) == 2:
        a = _rewrite_matlab_call_slices(colon_parts[0].strip())
        b = _rewrite_matlab_call_slices(colon_parts[1].strip())
        return f"_ml_colon({a}, {b})"
    if len(colon_parts) == 3:
        a = _rewrite_matlab_call_slices(colon_parts[0].strip())
        step = _rewrite_matlab_call_slices(colon_parts[1].strip())
        b = _rewrite_matlab_call_slices(colon_parts[2].strip())
        return f"_ml_colon({a}, {b}, {step})"
    return _rewrite_matlab_call_slices(arg)


def _rewrite_matlab_call_slices(text: str) -> str:
    """Rewrite MATLAB colon/slice arguments inside ``(...)`` into Python-parseable calls."""
    if ":" not in text:
        return text
    out: list[str] = []
    i = 0
    n = len(text)
    while i < n:
        if text[i] == "(":
            depth = 1
            j = i + 1
            while j < n and depth > 0:
                if text[j] == "(":
                    depth += 1
                elif text[j] == ")":
                    depth -= 1
                j += 1
            inner = text[i + 1 : j - 1]
            args = _split_top_level(inner, ",")
            rewritten = [_rewrite_colon_arg(a) for a in args]
            out.append("(" + ", ".join(rewritten) + ")")
            i = j
        else:
            out.append(text[i])
            i += 1
    return "".join(out)


def _rewrite_dynamic_fields(text: str) -> str:
    """Rewrite MATLAB dynamic field access ``obj.(expr)`` to ``_ml_getfield(obj, expr)``."""
    while True:
        m = re.search(r"\b([A-Za-z_]\w*)\.\(", text)
        if m is None:
            return text
        obj_name = m.group(1)
        start = m.start()
        open_idx = m.end() - 1
        depth = 1
        j = open_idx + 1
        n = len(text)
        while j < n and depth > 0:
            if text[j] == "(":
                depth += 1
            elif text[j] == ")":
                depth -= 1
            j += 1
        inner = text[open_idx + 1 : j - 1]
        text = text[:start] + f"_ml_getfield({obj_name}, {inner})" + text[j:]


def _rewrite_matlab_brackets(src: str) -> str:
    """Rewrite MATLAB ``[a; b; ...]``, ``name{i}``, ``obj.(f)``, and ``a(i:j,:,:)``."""
    # 1. Cell indexing: ident{expr} -> _ml_cget(ident, expr)
    out = re.sub(r"\b([A-Za-z_]\w*)\s*\{([^}]+)\}", r"_ml_cget(\1, \2)", src)
    # 2. Dynamic field access: ident.(expr) -> _ml_getfield(ident, expr)
    out = _rewrite_dynamic_fields(out)
    # 3. Colon/slice args inside (...): u(a:b, :, :) -> u(_ml_colon(a, b), _ML_COLON, _ML_COLON)
    out = _rewrite_matlab_call_slices(out)

    # 4. Rewrite top-level / nested [...] containing ';' into _ml_vcat(...)
    def _transform_brackets(text: str) -> str:
        res: list[str] = []
        i = 0
        n = len(text)
        while i < n:
            if text[i] == "[":
                # Find matching ']'
                depth = 1
                j = i + 1
                while j < n and depth > 0:
                    if text[j] == "[":
                        depth += 1
                    elif text[j] == "]":
                        depth -= 1
                    j += 1
                inner = text[i + 1 : j - 1]
                # Split inner on top-level ';'
                parts: list[str] = []
                cur: list[str] = []
                p_depth = 0
                b_depth = 0
                for ch in inner:
                    if ch == "(":
                        p_depth += 1
                    elif ch == ")":
                        p_depth -= 1
                    elif ch == "[":
                        b_depth += 1
                    elif ch == "]":
                        b_depth -= 1
                    if ch == ";" and p_depth == 0 and b_depth == 0:
                        part = "".join(cur).strip()
                        if part:
                            parts.append(_transform_brackets(part))
                        cur = []
                    else:
                        cur.append(ch)
                tail = "".join(cur).strip()
                if tail:
                    parts.append(_transform_brackets(tail))
                if ";" in inner:
                    res.append(f"_ml_vcat({', '.join(parts)})")
                else:
                    res.append(f"[{_transform_brackets(inner)}]")
                i = j
            else:
                res.append(text[i])
                i += 1
        return "".join(res)

    return _transform_brackets(out)


def inline(
    expr: Any,
    *arg_names: Any,
    _extra_env: dict[str, Any] | None = None,
    _default_x: bool = True,
) -> Callable[..., Any]:
    """MATLAB ``inline(expr[, arg1, ...])`` safe mathematical expression compiler."""
    import ast

    src = str(expr).strip()
    # Replace MATLAB operators and matrix/cell syntax with Python equivalents
    py_src = _rewrite_matlab_brackets(src)
    py_src = (
        py_src.replace(".^", "**")
        .replace("^", "**")
        .replace(".*", "*")
        .replace("./", "/")
    )
    py_src = re.sub(r"\b(\d+(?:\.\d*)?)i\b", r"\1j", py_src)
    tree = ast.parse(py_src, mode="eval")
    import matlab_runtime_numpy as ml

    if arg_names:
        params = [str(a) for a in arg_names]
    elif not _default_x:
        params = []
    else:
        # Infer free variables (MATLAB alphabetical order, x first if present)
        used: set[str] = set()
        for node in ast.walk(tree):
            if (
                isinstance(node, ast.Name)
                and not hasattr(ml, node.id)
                and node.id
                not in (
                    "i",
                    "j",
                    "pi",
                    "_ml_cget",
                    "_ml_vcat",
                    "_ml_colon",
                    "_ML_COLON",
                    "_ml_getfield",
                )
                and (_extra_env is None or node.id not in _extra_env)
            ):
                used.add(node.id)
        params = sorted(used) if used else ["x"]

    captured = dict(_extra_env) if _extra_env else {}
    op_aliases: dict[str, Any] = {
        "plus": ml.ml_add,
        "minus": ml.ml_sub,
        "uminus": ml.ml_neg,
        "uplus": ml.ml_pos,
        "times": ml.ml_times,
        "mtimes": ml.ml_mtimes,
        "rdivide": ml.ml_rdivide,
        "mrdivide": ml.ml_mrdivide,
        "ldivide": ml.ml_ldivide,
        "mldivide": ml.ml_mldivide,
        "power": ml.ml_power,
        "mpower": ml.ml_mpower,
        "eq": ml.ml_eq,
        "ne": ml.ml_ne,
        "lt": ml.ml_lt,
        "le": ml.ml_le,
        "gt": ml.ml_gt,
        "ge": ml.ml_ge,
        "and": ml.ml_and,
        "or": ml.ml_or,
        "not": ml.ml_not,
    }

    # Compile the MATLAB expression AST once into native Python bytecode for fast ODE RHS calls.
    _runtime_ns: dict[str, Any] = {
        "_ml_add": ml.ml_add,
        "_ml_sub": ml.ml_sub,
        "_ml_times": ml.ml_times,
        "_ml_rdivide": ml.ml_rdivide,
        "_ml_power": ml.ml_power,
        "_ml_pos": ml.ml_pos,
        "_ml_neg": ml.ml_neg,
        "_ml_get": ml.ml_get,
        "_ml_getfield": ml.ml_getfield,
        "_ml_horzcat": ml.ml_horzcat,
        "_ml_empty": ml.ml_empty,
        "_ml_cget": ml.ml_cell_get,
        "_ml_vcat": ml.ml_vertcat,
        "_ml_colon": ml.ml_colon,
        "_ML_COLON": ml.ML_COLON,
    }
    _param_set = set(params)
    _const_idx = [0]

    def _bind_const(val: Any) -> ast.Name:
        cname = f"_c{_const_idx[0]}"
        _const_idx[0] += 1
        _runtime_ns[cname] = val
        return ast.Name(id=cname, ctx=ast.Load())

    def _lower_ast(node: ast.AST) -> ast.expr:
        if isinstance(node, ast.Expression):
            return _lower_ast(node.body)
        if isinstance(node, ast.Constant):
            return ast.Constant(value=node.value)
        if isinstance(node, ast.List):
            if not node.elts:
                return ast.Call(func=ast.Name(id="_ml_empty", ctx=ast.Load()), args=[], keywords=[])
            return ast.Call(
                func=ast.Name(id="_ml_horzcat", ctx=ast.Load()),
                args=[_lower_ast(e) for e in node.elts],
                keywords=[],
            )
        if isinstance(node, ast.Name):
            nid = node.id
            if nid in ("_ml_cget", "_ml_vcat", "_ml_colon", "_ML_COLON", "_ml_getfield"):
                return ast.Name(id=nid, ctx=ast.Load())
            if nid in _param_set:
                return ast.Name(id=nid, ctx=ast.Load())
            if nid in captured:
                return _bind_const(captured[nid])
            if nid in op_aliases:
                return _bind_const(op_aliases[nid])
            if nid in ("i", "j"):
                return ast.Constant(value=1j)
            if hasattr(ml, nid):
                return _bind_const(getattr(ml, nid))
            try:
                return _bind_const(str2func(nid))
            except Exception:
                pass
            msg = f"inline: unknown symbol {nid!r}"
            raise NameError(msg)
        if isinstance(node, ast.Attribute):
            return ast.Call(
                func=ast.Name(id="_ml_getfield", ctx=ast.Load()),
                args=[_lower_ast(node.value), ast.Constant(value=node.attr)],
                keywords=[],
            )
        if isinstance(node, ast.UnaryOp):
            operand = _lower_ast(node.operand)
            if isinstance(node.op, ast.UAdd):
                return ast.Call(
                    func=ast.Name(id="_ml_pos", ctx=ast.Load()), args=[operand], keywords=[]
                )
            if isinstance(node.op, ast.USub):
                return ast.Call(
                    func=ast.Name(id="_ml_neg", ctx=ast.Load()), args=[operand], keywords=[]
                )
        if isinstance(node, ast.BinOp):
            lhs = _lower_ast(node.left)
            rhs = _lower_ast(node.right)
            op_map = {
                ast.Add: "_ml_add",
                ast.Sub: "_ml_sub",
                ast.Mult: "_ml_times",
                ast.Div: "_ml_rdivide",
                ast.Pow: "_ml_power",
            }
            op_name = op_map.get(type(node.op))
            if op_name is not None:
                return ast.Call(
                    func=ast.Name(id=op_name, ctx=ast.Load()), args=[lhs, rhs], keywords=[]
                )
        if isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in (
                "_ml_cget",
                "_ml_vcat",
                "_ml_colon",
                "_ml_getfield",
            ):
                return ast.Call(
                    func=ast.Name(id=node.func.id, ctx=ast.Load()),
                    args=[_lower_ast(a) for a in node.args],
                    keywords=[],
                )
            fn_expr = _lower_ast(node.func)
            cargs = [_lower_ast(a) for a in node.args]
            return ast.Call(
                func=ast.Name(id="_ml_get", ctx=ast.Load()),
                args=[fn_expr, *cargs],
                keywords=[],
            )
        msg = f"Unsupported expression in inline: {src!r}"
        raise ValueError(msg)

    body_expr = _lower_ast(tree)
    lam_ast = ast.Expression(
        body=ast.Lambda(
            args=ast.arguments(
                posonlyargs=[],
                args=[ast.arg(arg=p) for p in params],
                vararg=None,
                kwonlyargs=[],
                kw_defaults=[],
                kwarg=None,
                defaults=[],
            ),
            body=body_expr,
        )
    )
    ast.fix_missing_locations(lam_ast)
    _compiled: Callable[..., Any] = eval(compile(lam_ast, "<matlab_inline>", "eval"), _runtime_ns)
    _compiled.__name__ = src
    _compiled._matlab_inline_info = (src, params, captured)  # type: ignore[attr-defined]
    return _compiled


def eval_(expr: Any) -> Any:
    """Safe MATLAB ``eval`` for anonymous functions, ``@func`` handles, and math expressions."""
    if callable(expr):
        return expr
    s = str(expr).strip().rstrip(";")
    if not s:
        return None
    caller_env: dict[str, Any] = dict(_BASE_ASSIGNIN_ENV)
    cframe: Any = None
    try:
        cframe = sys._getframe(1)
        caller_env.update(cframe.f_globals)
        caller_env.update(cframe.f_locals)
        fkey = _frame_key(cframe)
        if fkey in _CALLER_ASSIGNIN_ENV:
            caller_env.update(_CALLER_ASSIGNIN_ENV[fkey])
    except ValueError:
        pass
    m_fh = re.match(r"^@\s*([A-Za-z_]\w*)$", s)
    if m_fh:
        return str2func(m_fh.group(1))
    m = re.match(r"^@\s*\(([^)]*)\)\s*(.+)$", s, flags=re.DOTALL)
    if m:
        params = [p.strip() for p in m.group(1).split(",") if p.strip()]
        body = m.group(2).strip()
        return inline(body, *params, _extra_env=caller_env)
    m_field_assign = re.match(
        r"^([A-Za-z_]\w*)\.([A-Za-z_]\w*)\s*=(?!=)\s*(.+)$", s, flags=re.DOTALL
    )
    if m_field_assign:
        obj_name = m_field_assign.group(1)
        field_name = m_field_assign.group(2)
        rhs_expr = m_field_assign.group(3).strip()
        m_rhs_anon = re.match(r"^@\s*\(([^)]*)\)\s*(.+)$", rhs_expr, flags=re.DOTALL)
        if m_rhs_anon:
            params = [p.strip() for p in m_rhs_anon.group(1).split(",") if p.strip()]
            val = inline(m_rhs_anon.group(2).strip(), *params, _extra_env=caller_env)
        else:
            val = inline(rhs_expr, _extra_env=caller_env, _default_x=False)()
        target_obj = caller_env.get(obj_name)
        updated = setfield(target_obj if target_obj is not None else ml_empty(), field_name, val)
        if cframe is not None:
            _CALLER_ASSIGNIN_ENV.setdefault(_frame_key(cframe), {})[obj_name] = updated
        else:
            _BASE_ASSIGNIN_ENV[obj_name] = updated
        return updated
    m_assign = re.match(r"^([A-Za-z_]\w*)\s*=(?!=)\s*(.+)$", s, flags=re.DOTALL)
    if m_assign:
        lhs_name = m_assign.group(1)
        rhs_expr = m_assign.group(2).strip()
        m_rhs_anon = re.match(r"^@\s*\(([^)]*)\)\s*(.+)$", rhs_expr, flags=re.DOTALL)
        if m_rhs_anon:
            params = [p.strip() for p in m_rhs_anon.group(1).split(",") if p.strip()]
            val = inline(m_rhs_anon.group(2).strip(), *params, _extra_env=caller_env)
        else:
            val = inline(rhs_expr, _extra_env=caller_env, _default_x=False)()
        if cframe is not None:
            _CALLER_ASSIGNIN_ENV.setdefault(_frame_key(cframe), {})[lhs_name] = val
        else:
            _BASE_ASSIGNIN_ENV[lhs_name] = val
        return val
    fn = inline(s, _extra_env=caller_env, _default_x=False)
    return fn()


def rethrow(me: Any) -> None:
    """MATLAB ``rethrow(ME)``."""
    if isinstance(me, BaseException):
        raise me
    msg = getattr(me, "message", str(me))
    err_id = getattr(me, "identifier", "MATLAB:error")
    raise MatlabError(str(msg), identifier=str(err_id))


def isclass(x: Any) -> NDArray[np.bool_]:
    return np.array([[isinstance(x, type) and issubclass(x, MatlabObject)]], dtype=np.bool_)


def ismethod(obj: Any, name: Any) -> NDArray[np.bool_]:
    cls = obj if isinstance(obj, type) else type(obj)
    has = hasattr(cls, str(name)) and callable(getattr(cls, str(name)))
    return np.array([[has]], dtype=np.bool_)


def isprop(obj: Any, name: Any) -> NDArray[np.bool_]:
    sname = str(name)
    if isinstance(obj, MatlabObject):
        cls = type(obj)
        has_dep = isinstance(inspect.getattr_static(cls, sname, None), property) or callable(
            getattr(cls, f"get_{sname}", None)
        )
        return np.array([[sname in obj.__dict__ or has_dep]], dtype=np.bool_)
    if isinstance(obj, MatlabStruct):
        return np.array([[sname in obj]], dtype=np.bool_)
    return np.array([[False]], dtype=np.bool_)


def symvar(expr: Any) -> list[list[str]]:
    """MATLAB ``symvar(S)`` returns a sorted cell column of variable identifiers in *expr*."""
    import re

    import matlab_runtime_numpy as ml

    text = str(expr)
    # Remove quoted strings
    text = re.sub(r"'[^']*'", " ", text)
    # Strip scientific notation exponents like 1e-5 / 2.3E+4
    text = re.sub(r"\b\d+(?:\.\d*)?[eEdD][+-]?\d+\b", " ", text)
    # Find identifiers not immediately followed by '(' (which are function calls)
    tokens = re.findall(r"\b([A-Za-z][A-Za-z0-9_]*)\b(?!\s*\()", text)
    exclude = {"i", "j", "pi", "inf", "Inf", "nan", "NaN", "eps", "true", "false", "end"}
    found = sorted({t for t in tokens if t not in exclude and not hasattr(ml, t)})
    return [[v] for v in found]


def assert_(cond: Any, *args: Any) -> None:
    """MATLAB ``assert(cond[, msgID, msg, ...])``."""
    from matlab_runtime_numpy.array import ml_bool
    from matlab_runtime_numpy.builtins import error

    if not ml_bool(cond):
        if args:
            error(*args)
        else:
            raise MatlabError("Assertion failed.", identifier="MATLAB:assertion:failed")


def dot(a: Any, b: Any, dim: Any = None) -> Any:
    ok, res = _obj_dispatch("dot", (a, b) if dim is None else (a, b, dim))
    if ok:
        return res
    aa, bb = ml_array(a), ml_array(b)
    axis = ml_int(dim) - 1 if dim is not None else (0 if aa.shape[0] > 1 else 1)
    return ml_array(np.sum(np.conj(aa) * bb, axis=axis, keepdims=True))


def cross(a: Any, b: Any, *args: Any) -> Any:
    ok, res = _obj_dispatch("cross", (a, b, *args))
    if ok:
        return res
    dim = args[0] if args else None
    aa, bb = ml_array(a), ml_array(b)
    axis = ml_int(dim) - 1 if dim is not None else (0 if aa.shape[0] == 3 else 1)
    return ml_array(np.cross(aa, bb, axis=axis))


def filter(b: Any, a: Any, x: Any, zi: Any = None, dim: Any = None) -> Any:
    """MATLAB 1D digital filter ``filter(b, a, x[, zi, dim])`` via ``scipy.signal.lfilter``."""
    bb = ml_array(b).ravel(order="F")
    aa = ml_array(a).ravel(order="F")
    xx = ml_array(x)
    axis = ml_int(dim) - 1 if dim is not None else (0 if xx.shape[0] > 1 else 1)
    if zi is not None and ml_array(zi).size > 0:
        y, zf = sp_signal.lfilter(bb, aa, xx, axis=axis, zi=ml_array(zi))
        return ml_return(np.asarray(y), np.asarray(zf))
    y = sp_signal.lfilter(bb, aa, xx, axis=axis)
    return np.asarray(y)


def conv(u: Any, v: Any, shape: str = "full") -> Any:
    ok, res = _obj_dispatch("conv", (u, v))
    if ok:
        return res
    uu = ml_array(u)
    vv = ml_array(v)
    mode = str(shape).lower()
    out = np.convolve(uu.ravel(order="F"), vv.ravel(order="F"), mode=mode)  # type: ignore[call-overload]
    if uu.shape[0] == 1 and uu.shape[1] > 1:
        return out.reshape((1, out.size))
    return out.reshape((out.size, 1))


def deconv(u: Any, v: Any) -> Any:
    q, r = np.polydiv(ml_array(u).ravel(order="F"), ml_array(v).ravel(order="F"))
    return ml_return(q.reshape((1, q.size)), r.reshape((1, r.size)))


def polyval(p: Any, x: Any, *extra: Any) -> Any:
    ok, res = _obj_dispatch("polyval", (p, x, *extra))
    if ok:
        return res
    pp = ml_array(p).ravel(order="F")
    xx = ml_array(x)
    return np.asarray(np.polyval(pp, xx))


def polyfit(*args: Any) -> Any:
    ok, res = _obj_dispatch("polyfit", args)
    if ok:
        return res
    x, y, n = args[0], args[1], args[2]
    xx = ml_array(x).ravel(order="F")
    yy = ml_array(y).ravel(order="F")
    return np.polyfit(xx, yy, ml_int(n)).reshape((1, -1))


def polyder(p: Any, *args: Any) -> Any:
    """MATLAB ``polyder(p)`` / ``polyder(a, b)`` / ``[q, d] = polyder(b, a)``."""
    ok, res = _obj_dispatch("polyder", (p, *args))
    if ok:
        return res
    pp = ml_array(p).ravel(order="F")
    if not args:
        d = np.polyder(pp)
        return d.reshape((1, d.size)) if d.size > 0 else np.array([[0.0]], dtype=pp.dtype)
    bb = ml_array(args[0]).ravel(order="F")
    if nargout() >= 2:
        num: NDArray[Any] = np.polysub(
            np.polymul(np.polyder(pp), bb), np.polymul(pp, np.polyder(bb))
        )
        den: NDArray[Any] = np.polymul(bb, bb)
        return ml_return(num.reshape((1, num.size)), den.reshape((1, den.size)))
    prod_d = np.polyder(np.polymul(pp, bb))
    return prod_d.reshape((1, prod_d.size))


def polyint(p: Any, k: Any = 0.0) -> Any:
    """MATLAB ``polyint(p, k)`` polynomial integration."""
    ok, res = _obj_dispatch("polyint", (p, k))
    if ok:
        return res
    pp = ml_array(p).ravel(order="F")
    out = np.polyint(pp, k=ml_scalar(k))
    return out.reshape((1, out.size))


def reallog(x: Any, *extra: Any) -> Any:
    """MATLAB ``reallog(x)`` natural logarithm for nonnegative real arrays."""
    ok, res = _obj_dispatch("reallog", (x, *extra))
    if ok:
        return res
    a = ml_array(x)
    if np.iscomplexobj(a) or bool(np.any(a < 0)):
        msg = "Reallog produced complex result."
        raise MatlabError(msg, identifier="MATLAB:reallog:complexResult")
    with np.errstate(divide="ignore"):
        return np.asarray(np.log(a))


def realsqrt(x: Any, *extra: Any) -> Any:
    """MATLAB ``realsqrt(x)`` square root for nonnegative real arrays."""
    ok, res = _obj_dispatch("realsqrt", (x, *extra))
    if ok:
        return res
    a = ml_array(x)
    if np.iscomplexobj(a) or bool(np.any(a < 0)):
        msg = "Realsqrt produced complex result."
        raise MatlabError(msg, identifier="MATLAB:realsqrt:complexResult")
    return np.asarray(np.sqrt(a))


def realpow(x: Any, y: Any, *extra: Any) -> Any:
    """MATLAB ``realpow(x, y)`` elementwise power returning real output or erroring."""
    ok, res = _obj_dispatch("realpow", (x, y, *extra))
    if ok:
        return res
    a = ml_array(x)
    b = ml_array(y)
    with np.errstate(invalid="ignore"):
        res_arr = np.power(a, b)
    if np.iscomplexobj(res_arr) or (
        np.issubdtype(res_arr.dtype, np.floating)
        and bool(np.any(np.isnan(res_arr) & ~np.isnan(a) & ~np.isnan(b)))
    ):
        msg = "Realpow produced complex result."
        raise MatlabError(msg, identifier="MATLAB:realpow:complexResult")
    return np.asarray(res_arr)


def mat2cell(x: Any, *dims: Any) -> Any:
    ok, res = _obj_dispatch("mat2cell", (x, *dims))
    if ok:
        return res
    a = ml_array(x)
    if len(dims) == 1:
        row_splits = [ml_int(v) for v in ml_array(dims[0]).ravel(order="F")]
        col_splits = [a.shape[1]]
    else:
        row_splits = [ml_int(v) for v in ml_array(dims[0]).ravel(order="F")]
        col_splits = [ml_int(v) for v in ml_array(dims[1]).ravel(order="F")]
    out: list[list[Any]] = []
    r0 = 0
    for rs in row_splits:
        row_cells: list[Any] = []
        c0 = 0
        for cs in col_splits:
            row_cells.append(a[r0 : r0 + rs, c0 : c0 + cs].copy())
            c0 += cs
        out.append(row_cells)
        r0 += rs
    return out


def cell2mat(c: Any) -> Any:
    cls = ml_object_class(c)
    if cls is not None and hasattr(cls, "cell2mat"):
        return cls.cell2mat(c)
    if isinstance(c, list):
        flat_objs = [
            v
            for row in (c if c and isinstance(c[0], list) else [c])
            for v in row
            if ml_object_class(v) is not None
        ]
        if flat_objs:
            owner_cls = ml_object_class(flat_objs[0])
            if owner_cls is not None and hasattr(owner_cls, "cell2mat"):
                return owner_cls.cell2mat(c)
        if not c:
            return ml_empty()
        rows_2d = c if isinstance(c[0], list) else [c]
        row_blocks = []
        for row in rows_2d:
            elems = [ml_array(el) for el in row]
            max_nd = _py_builtins.max(e.ndim for e in elems)
            if max_nd > 2:
                elems = [e.reshape(e.shape + (1,) * (max_nd - e.ndim)) for e in elems]
            row_blocks.append(np.concatenate(elems, axis=1))
        max_nd_r = _py_builtins.max(b.ndim for b in row_blocks)
        if max_nd_r > 2:
            row_blocks = [b.reshape(b.shape + (1,) * (max_nd_r - b.ndim)) for b in row_blocks]
        return np.concatenate(row_blocks, axis=0)
    return ml_array(c)


def num2cell(x: Any, *args: Any) -> Any:
    ok, res = _obj_dispatch("num2cell", (x, *args))
    if ok:
        return res
    dim = args[0] if args else None
    a = ml_array(x)
    if dim is None:
        return [[ml_array(a[r, c]) for c in range(a.shape[1])] for r in range(a.shape[0])]
    d = ml_int(dim)
    if d == 1:
        return [[a[:, c : c + 1].copy() for c in range(a.shape[1])]]
    if d == 2:
        return [[a[r : r + 1, :].copy()] for r in range(a.shape[0])]
    return [[a.copy()]]


def nnz(x: Any) -> NDArray[np.float64]:
    if sp_sparse.issparse(x):
        return ml_array(float(x.nnz))
    return ml_array(float(np.count_nonzero(ml_array(x))))


def nonzeros(x: Any) -> NDArray[Any]:
    if sp_sparse.issparse(x):
        return np.asarray(x.tocsc().data).reshape((-1, 1))
    a = ml_array(x).ravel(order="F")
    return np.asarray(a[a != 0]).reshape((-1, 1))


def logspace(a: Any, b: Any, n: Any = 50) -> NDArray[np.float64]:
    return np.logspace(float(ml_scalar(a)), float(ml_scalar(b)), ml_int(n)).reshape((1, -1))


# =========================================================================
# Sparse & Linear Algebra
# =========================================================================


def sparse(*args: Any) -> Any:
    """MATLAB ``sparse(A)`` / ``sparse(m, n)`` / ``sparse(i, j, v[, m, n])``."""
    if len(args) == 1:
        a = args[0]
        if sp_sparse.issparse(a):
            return a.tocsc()
        return sp_sparse.csc_matrix(ml_array(a))
    if len(args) == 2:
        return sp_sparse.csc_matrix((ml_int(args[0]), ml_int(args[1])), dtype=np.float64)
    ii = np.rint(ml_array(args[0]).ravel(order="F")).astype(np.intp) - 1
    jj = np.rint(ml_array(args[1]).ravel(order="F")).astype(np.intp) - 1
    vv = ml_array(args[2]).ravel(order="F")
    if vv.size == 1 and ii.size > 1:
        vv = np.full(ii.size, vv[0])
    if len(args) >= 5:
        m, n = ml_int(args[3]), ml_int(args[4])
    else:
        m = int(ii.max()) + 1 if ii.size else 0
        n = int(jj.max()) + 1 if jj.size else 0
    return sp_sparse.csc_matrix((vv, (ii, jj)), shape=(m, n))


def spdiags(b: Any, d: Any, m: Any = None, n: Any = None) -> Any:
    """MATLAB ``spdiags(B, d, m, n)``."""
    bb = ml_array(b)
    dd = np.rint(ml_array(d).ravel(order="F")).astype(np.intp)
    if dd.size == 1 and bb.ndim == 2 and bb.shape[0] == 1 and bb.shape[1] > 1:
        bb = bb.reshape((-1, 1))
    if m is None:
        m_int, n_int = bb.shape[0], bb.shape[0]
    elif n is None:
        m_int, n_int = ml_int(m), ml_int(m)
    else:
        m_int, n_int = ml_int(m), ml_int(n)
    # MATLAB stores diagonals in columns of B; scipy.sparse.spdiags takes rows.
    return sp_sparse.spdiags(bb.T, dd, m_int, n_int, format="csc")


def speye(m: Any, n: Any = None) -> Any:
    m_int = ml_int(m)
    n_int = m_int if n is None else ml_int(n)
    return sp_sparse.eye(m_int, n_int, format="csc")


def spones(s: Any) -> Any:
    if sp_sparse.issparse(s):
        out = s.tocsc().copy()
        out.data = np.ones_like(out.data, dtype=np.float64)
        return out
    a = ml_array(s)
    return sp_sparse.csc_matrix((a != 0).astype(np.float64))


def full(s: Any) -> NDArray[Any]:
    if sp_sparse.issparse(s):
        return np.asarray(s.toarray())
    return ml_array(s)


def issparse(x: Any) -> NDArray[np.bool_]:
    return np.array([[sp_sparse.issparse(x)]], dtype=np.bool_)


def eig(a: Any, *args: Any) -> Any:
    ok, res = _obj_dispatch("eig", (a, *args))
    if ok:
        return res
    b = args[0] if args else None
    aa = full(a)
    bb = full(b) if b is not None else None
    if nargout() <= 1:
        vals = sp_linalg.eigvals(aa, bb)
        return vals.reshape((-1, 1))
    vals, vecs = sp_linalg.eig(aa, bb)
    return ml_return(ml_array(vecs), np.diag(vals))


def eigs(a: Any, *args: Any) -> Any:
    ok, res = _obj_dispatch("eigs", (a, *args))
    if ok:
        return res
    k = 6
    sigma: Any = None
    which = "LM"
    b_mat: Any = None
    idx = 0
    if (
        args
        and not isinstance(args[0], (int, float, str, np.number))
        and ml_array(args[0]).size > 1
    ):
        b_mat = args[0]
        idx = 1
    if idx < len(args):
        k = ml_int(args[idx])
        idx += 1
    if idx < len(args):
        opt = args[idx]
        if isinstance(opt, str):
            which = opt.upper()
        else:
            sigma = float(ml_scalar(opt))
    mat = a if sp_sparse.issparse(a) else ml_array(a)
    n = mat.shape[0]
    k_eff = min(k, max(1, n - 2)) if sp_sparse.issparse(mat) and n > 2 else min(k, n)
    if not sp_sparse.issparse(mat) or k_eff >= n - 1:
        vals, vecs = sp_linalg.eig(full(mat), full(b_mat) if b_mat is not None else None)
        if sigma is not None:
            order = np.argsort(np.abs(vals - sigma))[:k]
        elif which in ("SM", "SMALLESTABS"):
            order = np.argsort(np.abs(vals))[:k]
        elif which in ("LR", "LARGESTREAL"):
            order = np.argsort(-vals.real)[:k]
        elif which in ("SR", "SMALLESTREAL"):
            order = np.argsort(vals.real)[:k]
        else:
            order = np.argsort(-np.abs(vals))[:k]
        vals = vals[order]
        vecs = vecs[:, order]
    else:
        vals, vecs = sp_sparse_linalg.eigs(mat, k=k_eff, M=b_mat, sigma=sigma, which=which)
    if nargout() <= 1:
        return vals.reshape((-1, 1))
    return ml_return(ml_array(vecs), np.diag(vals))


def lu(a: Any, *args: Any) -> Any:
    ok, res = _obj_dispatch("lu", (a, *args))
    if ok:
        return res
    vector_mode = any(isinstance(arg, str) and arg.lower() == "vector" for arg in args)
    if sp_sparse.issparse(a) and a.shape[0] == a.shape[1] and a.shape[0] > 0:
        a_csc = a.tocsc()
        if not np.issubdtype(a_csc.dtype, np.floating) and not np.issubdtype(
            a_csc.dtype, np.complexfloating
        ):
            a_csc = a_csc.astype(np.float64)
        sl = sp_sparse_linalg.splu(a_csc, permc_spec="NATURAL")
        n = a_csc.shape[0]
        rows_idx = sl.perm_r.astype(np.int32)
        cols_idx = np.arange(n, dtype=np.int32)
        pr = sp_sparse.csc_matrix(
            (np.ones(n, dtype=np.float64), (rows_idx, cols_idx)), shape=(n, n)
        )
        l_raw = sl.L.tocsc()
        u_mat = sl.U.tocsc()
        if nargout() <= 1:
            return u_mat
        if nargout() == 2:
            # MATLAB [L, U] = lu(S) satisfies L * U == S with row-permuted L
            l_perm = (pr.T @ l_raw).tocsc()
            return ml_return(l_perm, u_mat)
        if vector_mode:
            inv_p = (np.argsort(sl.perm_r) + 1).astype(np.float64).reshape((-1, 1))
            return ml_return(l_raw, u_mat, inv_p)
        return ml_return(l_raw, u_mat, pr)
    aa = full(a)
    if vector_mode:
        p_idx, l_mat, u_mat = sp_linalg.lu(aa, p_indices=True)
        # SciPy: A = (L @ U)[p_idx, :] => A[argsort(p_idx), :] = L @ U
        inv_p = (np.argsort(p_idx) + 1).astype(np.float64).reshape((-1, 1))
        if nargout() <= 1:
            return ml_array(u_mat)
        if nargout() == 2:
            return ml_return(ml_array(l_mat[p_idx, :]), ml_array(u_mat))
        return ml_return(ml_array(l_mat), ml_array(u_mat), inv_p)
    p, l_mat, u_mat = sp_linalg.lu(aa)
    if nargout() <= 1:
        return ml_array(u_mat)
    if nargout() == 2:
        return ml_return(ml_array(p @ l_mat), ml_array(u_mat))
    return ml_return(ml_array(l_mat), ml_array(u_mat), ml_array(p.T))


def join(a: Any, *args: Any) -> Any:
    ok, res = _obj_dispatch("join", (a, *args))
    if ok:
        return res
    sep = str(args[0]) if args else " "
    if isinstance(a, list):
        flat = [str(el) for row in (a if a and isinstance(a[0], list) else [a]) for el in row]
        return sep.join(flat)
    return str(a)


def chol(a: Any, *args: Any) -> Any:
    ok, res = _obj_dispatch("chol", (a, *args))
    if ok:
        return res
    uplo = str(args[0]) if args else "upper"
    lower = uplo.lower() == "lower"
    try:
        r = sp_linalg.cholesky(full(a), lower=lower)
        if nargout() <= 1:
            return ml_array(r)
        return ml_return(ml_array(r), ml_array(0.0))
    except sp_linalg.LinAlgError:
        if nargout() > 1:
            return ml_return(ml_empty(), ml_array(1.0))
        raise


def spalloc(m: Any, n: Any, nzmax: Any = 0) -> Any:
    """MATLAB ``spalloc(m, n, nzmax)`` creating an empty ``m x n`` sparse matrix."""
    _ = nzmax
    return sp_sparse.csc_matrix((ml_int(m), ml_int(n)), dtype=np.float64)


def integral(fun: Any, *args: Any) -> Any:
    """MATLAB ``integral(fun, a, b, ...)`` via OOP dispatch or ``scipy.integrate.quad``."""
    ok, res = _obj_dispatch("integral", (fun, *args))
    if ok:
        return res
    if len(args) < 2:
        raise MatlabError("MATLAB:integral:NotEnoughInputs", "integral requires (fun, a, b).")
    a_val = float(np.real(ml_scalar(args[0])))
    b_val = float(np.real(ml_scalar(args[1])))
    rtol = 1e-6
    atol = 1e-10
    idx = 2
    while idx + 1 < len(args):
        k = str(args[idx]).lower()
        if k == "reltol":
            rtol = float(np.real(ml_scalar(args[idx + 1])))
        elif k == "abstol":
            atol = float(np.real(ml_scalar(args[idx + 1])))
        idx += 2

    def _f(xv: float) -> Any:
        with nargout_context(1):
            return ml_scalar(fun(ml_array(xv)))

    sample = _f(0.5 * (a_val + b_val))
    if isinstance(sample, complex) or np.iscomplexobj(sample):
        re_v, _ = sp_integrate.quad(
            lambda x: float(np.real(_f(x))), a_val, b_val, epsabs=atol, epsrel=rtol
        )
        im_v, _ = sp_integrate.quad(
            lambda x: float(np.imag(_f(x))), a_val, b_val, epsabs=atol, epsrel=rtol
        )
        return ml_array(complex(re_v, im_v))
    val, _ = sp_integrate.quad(
        lambda x: float(np.real(_f(x))), a_val, b_val, epsabs=atol, epsrel=rtol
    )
    return ml_array(val)


def integral2(fun: Any, *args: Any) -> Any:
    """MATLAB ``integral2(fun, xmin, xmax, ymin, ymax, ...)`` with OOP dispatch first."""
    ok, res = _obj_dispatch("integral2", (fun, *args))
    if ok:
        return res
    if len(args) < 4:
        raise MatlabError(
            "MATLAB:integral2:NotEnoughInputs",
            "integral2 requires (fun, xmin, xmax, ymin, ymax).",
        )
    xmin = float(np.real(ml_scalar(args[0])))
    xmax = float(np.real(ml_scalar(args[1])))
    ymin_raw, ymax_raw = args[2], args[3]
    gfun: Any = (
        (lambda x: float(np.real(ml_scalar(ymin_raw(ml_array(x))))))
        if callable(ymin_raw)
        else float(np.real(ml_scalar(ymin_raw)))
    )
    hfun: Any = (
        (lambda x: float(np.real(ml_scalar(ymax_raw(ml_array(x))))))
        if callable(ymax_raw)
        else float(np.real(ml_scalar(ymax_raw)))
    )
    rtol = 1e-6
    atol = 1e-10
    idx = 4
    while idx + 1 < len(args):
        k = str(args[idx]).lower()
        if k == "reltol":
            rtol = float(np.real(ml_scalar(args[idx + 1])))
        elif k == "abstol":
            atol = float(np.real(ml_scalar(args[idx + 1])))
        idx += 2

    def _f2(yv: float, xv: float) -> Any:
        with nargout_context(1):
            return ml_scalar(fun(ml_array(xv), ml_array(yv)))

    xmid = 0.5 * (xmin + xmax)
    ymid = 0.5 * (
        (gfun(xmid) if callable(gfun) else gfun) + (hfun(xmid) if callable(hfun) else hfun)
    )
    sample = _f2(ymid, xmid)
    if isinstance(sample, complex) or np.iscomplexobj(sample):
        re_v, _ = sp_integrate.dblquad(
            lambda y, x: float(np.real(_f2(y, x))), xmin, xmax, gfun, hfun, epsabs=atol, epsrel=rtol
        )
        im_v, _ = sp_integrate.dblquad(
            lambda y, x: float(np.imag(_f2(y, x))), xmin, xmax, gfun, hfun, epsabs=atol, epsrel=rtol
        )
        return ml_array(complex(re_v, im_v))
    val, _ = sp_integrate.dblquad(
        lambda y, x: float(np.real(_f2(y, x))), xmin, xmax, gfun, hfun, epsabs=atol, epsrel=rtol
    )
    return ml_array(val)


def cond(a: Any, p: Any = 2) -> NDArray[np.float64]:
    ok, res = _obj_dispatch("cond", (a,))
    if ok:
        return ml_array(res)
    aa = full(a)
    if aa.size == 0:
        return ml_array(0.0)
    p_val: Any = "fro" if isinstance(p, str) and p.lower() == "fro" else ml_scalar(p)
    return ml_array(float(np.linalg.cond(aa, p=p_val)))


def rcond(a: Any) -> NDArray[np.float64]:
    c = float(np.linalg.cond(full(a), p=1))
    return ml_array(0.0 if c == 0 or not np.isfinite(c) else 1.0 / c)


def pinv(a: Any, tol: Any = None) -> Any:
    ok, res = _obj_dispatch("pinv", (a,))
    if ok:
        return res
    aa = full(a)
    if tol is not None:
        return ml_array(np.linalg.pinv(aa, rcond=float(ml_scalar(tol))))
    return ml_array(np.linalg.pinv(aa))


def null(a: Any, *args: Any) -> Any:
    ok, res = _obj_dispatch("null", (a, *args))
    if ok:
        return res
    tol = args[0] if args else None
    aa = full(a)
    kw = {"rcond": float(ml_scalar(tol))} if tol is not None else {}
    return ml_array(sp_linalg.null_space(aa, **kw))


def orth(a: Any, *args: Any) -> Any:
    ok, res = _obj_dispatch("orth", (a, *args))
    if ok:
        return res
    tol = args[0] if args else None
    aa = full(a)
    kw = {"rcond": float(ml_scalar(tol))} if tol is not None else {}
    return ml_array(sp_linalg.orth(aa, **kw))


def rank(a: Any, *args: Any) -> Any:
    ok, res = _obj_dispatch("rank", (a, *args))
    if ok:
        return res
    tol = args[0] if args else None
    aa = full(a)
    r = np.linalg.matrix_rank(aa, tol=float(ml_scalar(tol)) if tol is not None else None)
    return ml_array(float(r))


def rref(a: Any, tol: Any = None) -> Any:
    """MATLAB ``[R, p] = rref(A, tol)`` reduced row echelon form."""
    mat = full(a).astype(np.complex128 if np.iscomplexobj(full(a)) else np.float64).copy()
    m, n = mat.shape
    if tol is None:
        eps_val = float(np.finfo(np.float64).eps)
        inf_norm = float(np.linalg.norm(mat, np.inf)) if mat.size else 0.0
        tol_val = max(m, n) * eps_val * inf_norm
    else:
        tol_val = float(ml_scalar(tol))
    i = 0
    j = 0
    pivots: list[float] = []
    while i < m and j < n:
        col = np.abs(mat[i:m, j])
        k_rel = int(np.argmax(col))
        p_val = float(col[k_rel])
        k = k_rel + i
        if p_val <= tol_val:
            mat[i:m, j] = 0
            j += 1
        else:
            pivots.append(float(j + 1))
            mat[[i, k], j:n] = mat[[k, i], j:n]
            mat[i, j:n] = mat[i, j:n] / mat[i, j]
            for r in range(m):
                if r != i:
                    mat[r, j:n] -= mat[r, j] * mat[i, j:n]
            i += 1
            j += 1
    if nargout() <= 1:
        return mat
    p_vec = np.array([pivots], dtype=np.float64) if pivots else ml_empty()
    return ml_return(mat, p_vec)


def det(a: Any) -> Any:
    ok, res = _obj_dispatch("det", (a,))
    if ok:
        return res
    return ml_array(sp_linalg.det(full(a)))


def trace(a: Any) -> Any:
    ok, res = _obj_dispatch("trace", (a,))
    if ok:
        return res
    return ml_array(np.trace(full(a)))


def inv(a: Any, *args: Any) -> Any:
    ok, res = _obj_dispatch("inv", (a, *args))
    if ok:
        return res
    return ml_array(sp_linalg.inv(full(a)))


def expm(a: Any, *args: Any) -> Any:
    ok, res = _obj_dispatch("expm", (a, *args))
    if ok:
        return res
    return ml_array(sp_linalg.expm(full(a)))


def svds(a: Any, *args: Any) -> Any:
    ok, res = _obj_dispatch("svds", (a, *args))
    if ok:
        return res
    k = ml_int(args[0]) if args else 6
    mat = full(a)
    u, s, vh = sp_linalg.svd(mat, full_matrices=False)
    k_eff = min(k, s.size)
    u = u[:, :k_eff]
    s = s[:k_eff]
    v = vh[:k_eff, :].conj().T
    if nargout() <= 1:
        return s.reshape((-1, 1))
    return ml_return(ml_array(u), np.diag(s), ml_array(v))


def gmres(a: Any, b: Any, *args: Any) -> Any:
    ok, res = _obj_dispatch("gmres", (a, b, *args))
    if ok:
        return res
    b_vec = ml_array(b).ravel(order="F")
    restart = ml_int(args[0]) if len(args) >= 1 and ml_array(args[0]).size > 0 else None
    tol = float(ml_scalar(args[1])) if len(args) >= 2 and ml_array(args[1]).size > 0 else 1e-6
    maxiter = ml_int(args[2]) if len(args) >= 3 and ml_array(args[2]).size > 0 else None
    mat = a if sp_sparse.issparse(a) else full(a)
    x, info = sp_sparse_linalg.gmres(mat, b_vec, rtol=tol, restart=restart, maxiter=maxiter)
    x_col = x.reshape((-1, 1))
    if nargout() <= 1:
        return x_col
    flag = 0.0 if info == 0 else 1.0
    relres = float(np.linalg.norm(b_vec - mat @ x) / max(np.linalg.norm(b_vec), 1e-300))
    return ml_return(
        x_col, ml_array(flag), ml_array(relres), ml_array([0.0, 0.0]), ml_array([relres])
    )


def pcg(a: Any, b: Any, *args: Any) -> Any:
    ok, res = _obj_dispatch("pcg", (a, b, *args))
    if ok:
        return res
    b_vec = ml_array(b).ravel(order="F")
    tol = float(ml_scalar(args[0])) if len(args) >= 1 and ml_array(args[0]).size > 0 else 1e-6
    maxiter = ml_int(args[1]) if len(args) >= 2 and ml_array(args[1]).size > 0 else None
    mat = a if sp_sparse.issparse(a) else full(a)
    x, info = sp_sparse_linalg.cg(mat, b_vec, rtol=tol, maxiter=maxiter)
    x_col = x.reshape((-1, 1))
    if nargout() <= 1:
        return x_col
    flag = 0.0 if info == 0 else 1.0
    relres = float(np.linalg.norm(b_vec - mat @ x) / max(np.linalg.norm(b_vec), 1e-300))
    return ml_return(x_col, ml_array(flag), ml_array(relres), ml_array(0.0), ml_array([relres]))


def minres(a: Any, b: Any, *args: Any) -> Any:
    ok, res = _obj_dispatch("minres", (a, b, *args))
    if ok:
        return res
    b_vec = ml_array(b).ravel(order="F")
    tol = float(ml_scalar(args[0])) if len(args) >= 1 and ml_array(args[0]).size > 0 else 1e-6
    maxiter = ml_int(args[1]) if len(args) >= 2 and ml_array(args[1]).size > 0 else None
    mat = a if sp_sparse.issparse(a) else full(a)
    x, info = sp_sparse_linalg.minres(mat, b_vec, rtol=tol, maxiter=maxiter)
    x_col = x.reshape((-1, 1))
    if nargout() <= 1:
        return x_col
    flag = 0.0 if info == 0 else 1.0
    relres = float(np.linalg.norm(b_vec - mat @ x) / max(np.linalg.norm(b_vec), 1e-300))
    return ml_return(x_col, ml_array(flag), ml_array(relres), ml_array(0.0), ml_array([relres]))


def nchoosek(n: Any, k: Any) -> Any:
    n_arr = ml_array(n)
    k_val = ml_int(k)
    if n_arr.size == 1:
        return ml_array(float(sp_special.comb(float(ml_scalar(n_arr)), k_val, exact=False)))
    import itertools

    elems = n_arr.ravel(order="F")
    combos = list(itertools.combinations(elems, k_val))
    if not combos:
        return np.zeros((0, k_val), dtype=n_arr.dtype)
    return np.asarray(combos, dtype=n_arr.dtype)


def ellipj(u: Any, m: Any, *args: Any) -> Any:
    ok, res = _obj_dispatch("ellipj", (u, m, *args))
    if ok:
        return res
    u_arr = ml_array(u)
    m_arr = ml_array(m)
    sn, cn, dn, _ = sp_special.ellipj(u_arr, m_arr)
    if nargout() <= 1:
        return ml_array(sn)
    if nargout() == 2:
        return ml_return(ml_array(sn), ml_array(cn))
    return ml_return(ml_array(sn), ml_array(cn), ml_array(dn))


def ellipke(m: Any, *args: Any) -> Any:
    ok, res = _obj_dispatch("ellipke", (m, *args))
    if ok:
        return res
    m_arr = ml_array(m)
    k_val = sp_special.ellipk(m_arr)
    if nargout() <= 1:
        return ml_array(k_val)
    e_val = sp_special.ellipe(m_arr)
    return ml_return(ml_array(k_val), ml_array(e_val))


# =========================================================================
# MATLAB inputParser & validateattributes
# =========================================================================


class MatlabInputParser(MatlabHandleObject):
    """Pure-Python MATLAB ``inputParser`` implementation (handle semantics)."""

    def __init__(self) -> None:
        self.Required: list[tuple[str, Any]] = []
        self.Optional: list[tuple[str, Any, Any]] = []
        self.Parameters: dict[str, tuple[Any, Any]] = {}
        self.Results: MatlabStruct = MatlabStruct()
        self.UsingDefaults: list[list[str]] = [[]]
        self.KeepUnmatched: bool = False
        self.CaseSensitive: bool = False
        self.PartialMatching: bool = True
        self.Unmatched: MatlabStruct = MatlabStruct()

    @staticmethod
    def _validate(validator: Any, value: Any) -> bool:
        if validator is None:
            return True
        try:
            res = validator(value)
        except Exception:
            return False
        if res is None:
            return True
        return ml_bool(res)

    def addRequired(self, name: str, validator: Any = None) -> None:
        self.Required.append((str(name), validator))

    def addOptional(self, name: str, default: Any, validator: Any = None) -> None:
        self.Optional.append((str(name), default, validator))

    def addParameter(self, name: str, default: Any, validator: Any = None) -> None:
        self.Parameters[str(name)] = (default, validator)

    addParamValue = addParameter

    def parse(self, *args: Any) -> None:
        results: dict[str, Any] = {}
        defaults_used: list[str] = []
        idx = 0
        n_args = len(args)

        for name, validator in self.Required:
            if idx >= n_args:
                raise MatlabError(
                    f"Not enough input arguments: missing required argument '{name}'.",
                    "MATLAB:InputParser:NotEnoughInputs",
                )
            val = args[idx]
            if not self._validate(validator, val):
                raise MatlabError(
                    f"The value of '{name}' is invalid.",
                    "MATLAB:InputParser:ArgumentFailedValidation",
                )
            results[name] = val
            idx += 1

        for name, default, validator in self.Optional:
            if idx < n_args:
                val = args[idx]
                # Stop consuming optionals if this looks like a known parameter name
                is_param_key = isinstance(val, str) and any(
                    (k == val if self.CaseSensitive else k.lower() == val.lower())
                    for k in self.Parameters
                )
                if not is_param_key and self._validate(validator, val):
                    results[name] = val
                    idx += 1
                    continue
            results[name] = default
            defaults_used.append(name)

        for name, (default, _) in self.Parameters.items():
            results[name] = default
            defaults_used.append(name)

        while idx + 1 < n_args:
            key = str(args[idx])
            val = args[idx + 1]
            matched: str | None = None
            for pname in self.Parameters:
                if (pname == key) or (not self.CaseSensitive and pname.lower() == key.lower()):
                    matched = pname
                    break
            if matched is not None:
                _, validator = self.Parameters[matched]
                if not self._validate(validator, val):
                    raise MatlabError(
                        f"The value of '{matched}' is invalid.",
                        "MATLAB:InputParser:ArgumentFailedValidation",
                    )
                results[matched] = val
                if matched in defaults_used:
                    defaults_used.remove(matched)
            elif self.KeepUnmatched:
                setattr(self.Unmatched, key, val)
            idx += 2

        self.Results = MatlabStruct(**results)
        self.UsingDefaults = [defaults_used] if defaults_used else []


def inputParser() -> MatlabInputParser:
    return MatlabInputParser()


def addRequired(p: MatlabInputParser, name: str, validator: Any = None) -> None:
    p.addRequired(name, validator)


def addOptional(p: MatlabInputParser, name: str, default: Any, validator: Any = None) -> None:
    p.addOptional(name, default, validator)


def addParameter(p: MatlabInputParser, name: str, default: Any, validator: Any = None) -> None:
    p.addParameter(name, default, validator)


addParamValue = addParameter


def parse(p: MatlabInputParser, *args: Any) -> None:
    p.parse(*args)


def validateattributes(a: Any, classes: Any, attributes: Any, *_extra: Any) -> None:
    """MATLAB ``validateattributes(A, classes, attributes)``."""
    import matlab_runtime_numpy as ml

    cls_list = [str(c) for c in _flatten_cell_strings(classes)]
    if cls_list:
        ok_cls = False
        for cname in cls_list:
            low = cname.lower()
            if low == "numeric" and ml_bool(ml.isnumeric(a)):
                ok_cls = True
            elif low == "logical" and ml_bool(ml.islogical(a)):
                ok_cls = True
            elif low == "char" and ml_bool(ml.ischar(a)):
                ok_cls = True
            elif low == "float" and ml_bool(ml.isfloat(a)):
                ok_cls = True
            elif ml_bool(ml.isa(a, cname)):
                ok_cls = True
        if not ok_cls:
            raise MatlabError(
                f"Expected input to be one of these types: {', '.join(cls_list)}.",
                "MATLAB:invalidType",
            )

    attrs = list(_flatten_cell_items(attributes))
    arr = ml_array(a) if ml_bool(ml.isnumeric(a)) or ml_bool(ml.islogical(a)) else None
    i = 0
    while i < len(attrs):
        attr = attrs[i]
        if isinstance(attr, str):
            low = attr.lower()
            if low == "scalar" and (arr is None or arr.size != 1):
                raise MatlabError("Expected input to be a scalar.", "MATLAB:expectedScalar")
            elif low == "vector" and (arr is None or (arr.ndim == 2 and min(arr.shape) > 1)):
                raise MatlabError("Expected input to be a vector.", "MATLAB:expectedVector")
            elif low == "nonempty" and (arr is not None and arr.size == 0):
                raise MatlabError("Expected input to be nonempty.", "MATLAB:expectedNonempty")
            elif low == "real" and (
                arr is not None and np.iscomplexobj(arr) and np.any(arr.imag != 0)
            ):
                raise MatlabError("Expected input to be real.", "MATLAB:expectedReal")
            elif low == "finite" and (arr is not None and not np.all(np.isfinite(arr))):
                raise MatlabError("Expected input to be finite.", "MATLAB:expectedFinite")
            elif low == "nonnegative" and (arr is not None and np.any(np.real(arr) < 0)):
                raise MatlabError("Expected input to be nonnegative.", "MATLAB:expectedNonnegative")
            elif low == "positive" and (arr is not None and np.any(np.real(arr) <= 0)):
                raise MatlabError("Expected input to be positive.", "MATLAB:expectedPositive")
            elif low == "integer" and (
                arr is not None
                and not np.all(np.isfinite(arr) & (np.floor(np.real(arr)) == np.real(arr)))
            ):
                raise MatlabError("Expected input to be integer-valued.", "MATLAB:expectedInteger")
            elif low in (">", ">=", "<", "<=", "size", "numel", "nrows", "ncols", "ndims"):
                if i + 1 < len(attrs) and arr is not None:
                    bound = attrs[i + 1]
                    bval = float(ml_scalar(bound)) if low in (">", ">=", "<", "<=") else bound
                    if low == ">" and not np.all(np.real(arr) > bval):
                        raise MatlabError("Value failed > check.", "MATLAB:notGreater")
                    elif low == ">=" and not np.all(np.real(arr) >= bval):
                        raise MatlabError("Value failed >= check.", "MATLAB:notGreaterEqual")
                    elif low == "<" and not np.all(np.real(arr) < bval):
                        raise MatlabError("Value failed < check.", "MATLAB:notLess")
                    elif low == "<=" and not np.all(np.real(arr) <= bval):
                        raise MatlabError("Value failed <= check.", "MATLAB:notLessEqual")
                i += 1
        i += 1


def _flatten_cell_items(c: Any) -> list[Any]:
    if isinstance(c, list):
        out: list[Any] = []
        for item in c:
            if isinstance(item, list):
                out.extend(_flatten_cell_items(item))
            else:
                out.append(item)
        return out
    return [c]


def _flatten_cell_strings(c: Any) -> list[str]:
    return [str(x) for x in _flatten_cell_items(c)]


def hess(a: Any) -> Any:
    h, q = sp_linalg.hessenberg(full(a), calc_q=True)
    if nargout() <= 1:
        return ml_array(h)
    return ml_return(ml_array(q), ml_array(h))


def schur(a: Any, flag: str = "real") -> Any:
    output = "complex" if str(flag).lower() == "complex" else "real"
    t, z = sp_linalg.schur(full(a), output=output)
    if nargout() <= 1:
        return ml_array(t)
    return ml_return(ml_array(z), ml_array(t))


def balance(a: Any) -> Any:
    b, t = sp_linalg.matrix_balance(full(a))
    if nargout() <= 1:
        return ml_array(b)
    return ml_return(ml_array(t), ml_array(b))


def sylvester(a: Any, b: Any, c: Any) -> NDArray[Any]:
    return ml_array(sp_linalg.solve_sylvester(full(a), full(b), full(c)))


def qz(a: Any, b: Any, flag: Any = "complex") -> Any:
    """MATLAB ``[AA, BB, Q, Z] = qz(A, B[, 'complex'|'real'])`` with ``Q*A*Z = AA, Q*B*Z = BB``."""
    aa_in = np.asarray(full(a))
    bb_in = np.asarray(full(b))
    output = "real" if (flag is not None and str(flag).lower() == "real") else "complex"
    aa, bb, q_sp, z_sp = sp_linalg.qz(aa_in, bb_in, output=output)
    q_ml = q_sp.conj().T
    z_ml = z_sp
    if (
        output == "complex"
        and not np.iscomplexobj(aa_in)
        and not np.iscomplexobj(bb_in)
        and np.all(aa.imag == 0)
        and np.all(bb.imag == 0)
        and np.all(q_ml.imag == 0)
        and np.all(z_ml.imag == 0)
    ):
        aa = aa.real.copy()
        bb = bb.real.copy()
        q_ml = q_ml.real.copy()
        z_ml = z_ml.real.copy()
    nout = nargout()
    if nout <= 1:
        return ml_array(aa)
    if nout == 2:
        return ml_return(ml_array(aa), ml_array(bb))
    if nout == 3:
        return ml_return(ml_array(aa), ml_array(bb), ml_array(q_ml))
    return ml_return(ml_array(aa), ml_array(bb), ml_array(q_ml), ml_array(z_ml))


def ordqz(aa: Any, bb: Any, q: Any, z: Any, select: Any) -> Any:
    """MATLAB ``[AAS, BBS, QS, ZS] = ordqz(AA, BB, Q, Z, select)``."""
    aa_arr = np.asarray(full(aa))
    bb_arr = np.asarray(full(bb))
    q_arr = np.asarray(full(q))
    z_arr = np.asarray(full(z))
    is_cplx = any(np.iscomplexobj(x) for x in (aa_arr, bb_arr, q_arr, z_arr))
    if isinstance(select, str):
        sort_map = {"lhp": "lhp", "rhp": "rhp", "udi": "iuc", "udo": "ouc"}
        sort_key = sort_map.get(select.lower(), select.lower())
        output = "complex" if is_cplx else "real"
        aas, bbs, _, _, q_inc, z_inc = sp_linalg.ordqz(
            aa_arr, bb_arr, sort=sort_key, output=output
        )
        qs = q_inc.conj().T @ q_arr
        zs = z_arr @ z_inc
    else:
        sel_mask = (ml_array(select).ravel(order="F") != 0).astype(np.int32)
        if is_cplx:
            res = sp_linalg.lapack.ztgsen(
                sel_mask,
                aa_arr.astype(np.complex128),
                bb_arr.astype(np.complex128),
                q_arr.conj().T.astype(np.complex128),
                z_arr.astype(np.complex128),
            )
            aas, bbs, qs_sp, zs = res[0], res[1], res[4], res[5]
        else:
            res = sp_linalg.lapack.dtgsen(
                sel_mask,
                aa_arr.astype(np.float64),
                bb_arr.astype(np.float64),
                q_arr.T.astype(np.float64),
                z_arr.astype(np.float64),
            )
            aas, bbs, qs_sp, zs = res[0], res[1], res[5], res[6]
        qs = qs_sp.conj().T
    return ml_return(ml_array(aas), ml_array(bbs), ml_array(qs), ml_array(zs))


def ordschur(u: Any, t: Any, select: Any) -> Any:
    """MATLAB ``[US, TS] = ordschur(U, T, select)``."""
    u_arr = np.asarray(full(u))
    t_arr = np.asarray(full(t))
    is_cplx = np.iscomplexobj(u_arr) or np.iscomplexobj(t_arr)
    if isinstance(select, str):
        sort_map = {"lhp": "lhp", "rhp": "rhp", "udi": "iuc", "udo": "ouc"}
        sort_key = sort_map.get(select.lower(), select.lower())
        output = "complex" if is_cplx else "real"
        ts, u_inc, _ = sp_linalg.schur(t_arr, output=output, sort=sort_key)
        us = u_arr @ u_inc
    else:
        sel_mask = (ml_array(select).ravel(order="F") != 0).astype(np.int32)
        if is_cplx:
            res = sp_linalg.lapack.ztrsen(
                sel_mask, t_arr.astype(np.complex128), u_arr.astype(np.complex128)
            )
            ts, us = res[0], res[1]
        else:
            res = sp_linalg.lapack.dtrsen(
                sel_mask, t_arr.astype(np.float64), u_arr.astype(np.float64)
            )
            ts, us = res[0], res[1]
    if nargout() <= 1:
        return ml_array(ts)
    return ml_return(ml_array(us), ml_array(ts))


def rsf2csf(u: Any, t: Any) -> Any:
    """MATLAB ``[U, T] = rsf2csf(U, T)`` converting real Schur form to complex Schur form."""
    u_arr = np.asarray(full(u))
    t_arr = np.asarray(full(t))
    t_c, u_c = sp_linalg.rsf2csf(t_arr, u_arr)
    if nargout() <= 1:
        return ml_array(t_c)
    return ml_return(ml_array(u_c), ml_array(t_c))


def lyap(a: Any, b: Any, c: Any = None, e: Any = None) -> NDArray[Any]:
    """MATLAB ``lyap`` solving ``A*X + X*A' + Q = 0`` or Sylvester ``A*X + X*B + C = 0``."""
    aa = np.asarray(full(a))
    bb = np.asarray(full(b))
    c_empty = c is None or (ml_array(c).size == 0)
    e_empty = e is None or (ml_array(e).size == 0)
    if c_empty and e_empty:
        # Continuous Lyapunov: A*X + X*A' + Q = 0  =>  A*X + X*A' = -Q
        if np.iscomplexobj(aa) or np.iscomplexobj(bb):
            return ml_array(sp_linalg.solve_sylvester(aa, aa.conj().T, -bb))
        return ml_array(sp_linalg.solve_continuous_lyapunov(aa, -bb))
    if c_empty and not e_empty:
        # Generalized Lyapunov: A*X*E' + E*X*A' + Q = 0
        ee = np.asarray(full(e))
        a_eff = sp_linalg.solve(ee, aa)
        q_eff = sp_linalg.solve(ee, bb)
        q_eff = sp_linalg.solve(ee, q_eff.conj().T).conj().T
        if np.iscomplexobj(a_eff) or np.iscomplexobj(q_eff):
            return ml_array(sp_linalg.solve_sylvester(a_eff, a_eff.conj().T, -q_eff))
        return ml_array(sp_linalg.solve_continuous_lyapunov(a_eff, -q_eff))
    # 3-argument Sylvester form: A*X + X*B + C = 0  =>  A*X + X*B = -C
    cc = np.asarray(full(c))
    return ml_array(sp_linalg.solve_sylvester(aa, bb, -cc))


def dlyap(a: Any, b: Any, c: Any = None, e: Any = None) -> NDArray[Any]:
    """MATLAB ``dlyap`` solving ``A*X*A' - X + Q = 0`` or ``A*X*B - X + C = 0``."""
    aa = np.asarray(full(a))
    bb = np.asarray(full(b))
    c_empty = c is None or (ml_array(c).size == 0)
    e_empty = e is None or (ml_array(e).size == 0)
    if c_empty and e_empty:
        return ml_array(sp_linalg.solve_discrete_lyapunov(aa, bb))
    if c_empty and not e_empty:
        ee = np.asarray(full(e))
        a_eff = sp_linalg.solve(ee, aa)
        q_eff = sp_linalg.solve(ee, bb)
        q_eff = sp_linalg.solve(ee, q_eff.conj().T).conj().T
        return ml_array(sp_linalg.solve_discrete_lyapunov(a_eff, q_eff))
    # Generalized discrete Sylvester: A*X*B - X + C = 0 => A*X*B - X = -C
    # Complex Schur reduction: A = U*Ta*U^H, B = V*Tb*V^H => Ta*Y*Tb - Y = -U^H*C*V
    cc = np.asarray(full(c))
    ta, ua = sp_linalg.schur(aa, output="complex")
    tb, vb = sp_linalg.schur(bb, output="complex")
    rhs = -(ua.conj().T @ cc @ vb)
    m, n = rhs.shape
    y = np.zeros((m, n), dtype=np.complex128)
    eye_m = np.eye(m, dtype=np.complex128)
    for k in range(n):
        b_col = rhs[:, k].copy()
        if k > 0:
            b_col -= ta @ (y[:, :k] @ tb[:k, k])
        mat = tb[k, k] * ta - eye_m
        y[:, k] = sp_linalg.solve_triangular(mat, b_col, lower=False)
    x = ua @ y @ vb.conj().T
    if not (np.iscomplexobj(aa) or np.iscomplexobj(bb) or np.iscomplexobj(cc)):
        x = x.real
    return ml_array(x)


def pol2cart(th: Any, rho: Any = None, z: Any = None) -> Any:
    """MATLAB ``[x, y[, z]] = pol2cart(th, rho[, z])`` with OOP dispatch."""
    args_tuple = (th,) if rho is None else ((th, rho) if z is None else (th, rho, z))
    owner = ml_find_method_owner("pol2cart", args_tuple)
    if owner is not None:
        cls, attr = owner
        return getattr(cls, attr)(*args_tuple)
    if rho is None:
        raise MatlabError("MATLAB:pol2cart:NotEnoughInputs", "pol2cart requires at least 2 inputs.")
    th_a = ml_array(th)
    rho_a = ml_array(rho)
    x = rho_a * np.cos(th_a)
    y = rho_a * np.sin(th_a)
    if z is not None:
        return ml_return(ml_array(x), ml_array(y), ml_array(z))
    return ml_return(ml_array(x), ml_array(y))


def cart2pol(x: Any, y: Any = None, z: Any = None) -> Any:
    """MATLAB ``[th, rho[, z]] = cart2pol(x, y[, z])`` with OOP dispatch."""
    args_tuple = (x,) if y is None else ((x, y) if z is None else (x, y, z))
    owner = ml_find_method_owner("cart2pol", args_tuple)
    if owner is not None:
        cls, attr = owner
        return getattr(cls, attr)(*args_tuple)
    if y is None:
        raise MatlabError("MATLAB:cart2pol:NotEnoughInputs", "cart2pol requires at least 2 inputs.")
    x_a = ml_array(x)
    y_a = ml_array(y)
    th = np.arctan2(y_a, x_a)
    rho = np.hypot(x_a, y_a)
    if z is not None:
        return ml_return(ml_array(th), ml_array(rho), ml_array(z))
    return ml_return(ml_array(th), ml_array(rho))


def sph2cart(azimuth: Any, elevation: Any = None, r: Any = None) -> Any:
    """MATLAB ``[x, y, z] = sph2cart(azimuth, elevation, r)`` with OOP dispatch."""
    args_tuple = tuple(a for a in (azimuth, elevation, r) if a is not None)
    owner = ml_find_method_owner("sph2cart", args_tuple)
    if owner is not None:
        cls, attr = owner
        return getattr(cls, attr)(*args_tuple)
    if elevation is None or r is None:
        raise MatlabError("MATLAB:sph2cart:NotEnoughInputs", "sph2cart requires 3 inputs.")
    az_a = ml_array(azimuth)
    el_a = ml_array(elevation)
    r_a = ml_array(r)
    rcos_el = r_a * np.cos(el_a)
    x = rcos_el * np.cos(az_a)
    y = rcos_el * np.sin(az_a)
    z = r_a * np.sin(el_a)
    return ml_return(ml_array(x), ml_array(y), ml_array(z))


def cart2sph(x: Any, y: Any = None, z: Any = None) -> Any:
    """MATLAB ``[azimuth, elevation, r] = cart2sph(x, y, z)`` with OOP dispatch."""
    args_tuple = tuple(a for a in (x, y, z) if a is not None)
    owner = ml_find_method_owner("cart2sph", args_tuple)
    if owner is not None:
        cls, attr = owner
        return getattr(cls, attr)(*args_tuple)
    if y is None or z is None:
        raise MatlabError("MATLAB:cart2sph:NotEnoughInputs", "cart2sph requires 3 inputs.")
    x_a = ml_array(x)
    y_a = ml_array(y)
    z_a = ml_array(z)
    hypot_xy = np.hypot(x_a, y_a)
    azimuth = np.arctan2(y_a, x_a)
    elevation = np.arctan2(z_a, hypot_xy)
    r = np.hypot(hypot_xy, z_a)
    return ml_return(ml_array(azimuth), ml_array(elevation), ml_array(r))


def ver(toolbox: Any = None) -> Any:
    """MATLAB ``ver([toolbox])`` stub: returns empty struct/array for optional toolboxes."""
    if toolbox is None:
        return MatlabStruct(Name="MATLAB", Version="26.1", Release="(R2026a)", Date="2026-01-01")
    return ml_empty()


def _legendre_normalized_all(n: int, x_flat: NDArray[np.float64], mode: str) -> NDArray[np.float64]:
    """Compute MATLAB ``legendre(n, x, 'norm'|'sch')`` via O(n)-step vectorized recurrence."""
    nx = x_flat.size
    if n == 0:
        out = np.empty((1, nx), dtype=np.float64)
        out[0, :] = 1.0 if mode == "sch" else math.sqrt(0.5)
        return out
    sin_t = np.sqrt(np.maximum(0.0, 1.0 - x_flat * x_flat))
    # Maintain rows m = 0..ell at each degree ell (vectorized across m and x)
    p_prev2 = np.full((1, nx), math.sqrt(0.5), dtype=np.float64)
    p_prev1 = np.empty((2, nx), dtype=np.float64)
    p_prev1[0, :] = math.sqrt(3.0) * x_flat * p_prev2[0, :]
    p_prev1[1, :] = math.sqrt(1.5) * sin_t * p_prev2[0, :]
    for ell in range(2, n + 1):
        p_curr = np.empty((ell + 1, nx), dtype=np.float64)
        m_vec = np.arange(ell - 1, dtype=np.float64)
        denom = float(ell * ell) - m_vec * m_vec
        a_lm = np.sqrt((4.0 * ell * ell - 1.0) / denom)[:, None]
        b_lm = np.sqrt(
            ((2.0 * ell + 1.0) * ((ell - 1.0) * (ell - 1.0) - m_vec * m_vec))
            / ((2.0 * ell - 3.0) * denom)
        )[:, None]
        p_curr[: ell - 1, :] = a_lm * x_flat[None, :] * p_prev1[: ell - 1, :] - b_lm * p_prev2
        p_curr[ell - 1, :] = math.sqrt(2.0 * ell + 1.0) * x_flat * p_prev1[ell - 1, :]
        p_curr[ell, :] = math.sqrt((2.0 * ell + 1.0) / (2.0 * ell)) * sin_t * p_prev1[ell - 1, :]
        p_prev2 = p_prev1
        p_prev1 = p_curr
    out = p_prev1
    if mode == "sch":
        out = out.copy()
        out[0, :] *= 1.0 / math.sqrt(n + 0.5)
        out[1:, :] *= math.sqrt(2.0 / (n + 0.5))
    return out


def legendre(n: Any, x: Any, normalize: str = "unnorm") -> NDArray[Any]:
    """MATLAB ``P = legendre(n, X[, normalize])`` for ``'unnorm'``, ``'sch'``, ``'norm'``."""
    n_int = ml_int(n)
    if n_int < 0:
        raise MatlabError(
            "MATLAB:legendre:InvalidN",
            "Degree N must be a non-negative integer.",
        )
    mode = str(normalize).lower()
    if mode not in ("unnorm", "sch", "norm"):
        raise MatlabError(
            "MATLAB:legendre:InvalidNormalize",
            f"Unknown normalization {normalize!r}; expected 'unnorm', 'sch', or 'norm'.",
        )
    x_arr = ml_array(x)
    x_f = np.asarray(x_arr, dtype=np.float64)
    is_vec_or_scalar = x_f.ndim <= 2 and (x_f.ndim < 2 or min(x_f.shape) <= 1)
    if x_f.size == 0:
        if is_vec_or_scalar:
            return np.zeros((n_int + 1, 0), dtype=np.float64)
        return np.zeros((n_int + 1, *x_f.shape), dtype=np.float64)

    x_flat = x_f.ravel(order="F")
    if mode == "unnorm":
        out = np.empty((n_int + 1, x_flat.size), dtype=np.float64)
        for m in range(n_int + 1):
            out[m, :] = sp_special.lpmv(m, n_int, x_flat)
    else:
        out = _legendre_normalized_all(n_int, x_flat, mode)

    if is_vec_or_scalar:
        return ml_array(out)
    return out.reshape((n_int + 1, *x_f.shape), order="F")


def repelem(v: Any, *reps: Any) -> NDArray[Any]:
    """MATLAB ``repelem(v, n)`` or ``repelem(A, r1, r2, ...)`` (WASM32 int32-safe)."""
    a = ml_array(v)
    if len(reps) == 1:
        r_arr = ml_array(reps[0]).ravel(order="F").astype(np.int32)
        rep_arg: Any = int(r_arr[0]) if r_arr.size == 1 else r_arr
        axis = 1 if (a.ndim == 2 and a.shape[0] == 1) else 0
        return ml_array(np.repeat(a, rep_arg, axis=axis))
    out = a
    for ax, r in enumerate(reps):
        if ax >= out.ndim:
            out = np.expand_dims(out, axis=ax)
        r_arr = ml_array(r).ravel(order="F").astype(np.int32)
        rep_arg = int(r_arr[0]) if r_arr.size == 1 else r_arr
        out = np.repeat(out, rep_arg, axis=ax)
    return ml_array(out)


def interp1(*args: Any) -> NDArray[Any]:
    """MATLAB ``interp1(x, v, xq[, method][, extrap])`` supporting real and complex values."""
    if len(args) < 2:
        raise MatlabError("MATLAB:interp1:NotEnoughInputs", "interp1 requires at least 2 inputs.")
    # Determine whether x was omitted: interp1(v, xq, ...)
    method = "linear"
    extrap: Any = None
    num_args: list[Any] = []
    str_args: list[str] = []
    for a in args:
        if isinstance(a, str):
            str_args.append(a)
        else:
            num_args.append(a)
    if str_args:
        for s in str_args:
            low = s.lower()
            if low == "extrap":
                extrap = "extrap"
            else:
                method = low
    if len(num_args) == 2:
        v_raw, xq_raw = num_args[0], num_args[1]
        v_arr = ml_array(v_raw)
        n_pts = v_arr.shape[0] if v_arr.shape[0] > 1 else v_arr.shape[1]
        x_vec = np.arange(1, n_pts + 1, dtype=np.float64)
    elif len(num_args) >= 3:
        x_raw, v_raw, xq_raw = num_args[0], num_args[1], num_args[2]
        if len(num_args) >= 4:
            extrap = float(np.real(ml_scalar(num_args[3])))
        x_vec = ml_array(x_raw).ravel(order="F").astype(np.float64)
        v_arr = ml_array(v_raw)
    else:
        raise MatlabError("MATLAB:interp1:InvalidInputs", "Invalid inputs to interp1.")

    xq_arr = ml_array(xq_raw)
    xq_shape = xq_arr.shape
    xq_flat = xq_arr.ravel(order="F").astype(np.float64)

    # Normalize v_arr to (n_pts, n_cols)
    is_row_v = v_arr.ndim == 2 and v_arr.shape[0] == 1 and x_vec.size > 1
    if is_row_v:
        v_mat = v_arr.reshape((-1, 1))
    elif v_arr.ndim == 2 and v_arr.shape[0] == x_vec.size:
        v_mat = v_arr
    else:
        v_mat = v_arr.reshape((x_vec.size, -1), order="F")

    # Ensure x_vec is strictly increasing for SciPy interpolators
    if x_vec.size > 1 and x_vec[0] > x_vec[-1]:
        order = np.argsort(x_vec)
        x_vec = x_vec[order]
        v_mat = v_mat[order, :]

    def _interp_real_col(y_col: NDArray[np.float64]) -> NDArray[np.float64]:
        if method in ("spline", "v5cubic", "cubic"):
            cs = sp_interpolate.CubicSpline(x_vec, y_col, bc_type="not-a-knot", extrapolate=True)
            out = np.asarray(cs(xq_flat), dtype=np.float64)
            if extrap is not None and extrap != "extrap":
                mask = (xq_flat < x_vec[0]) | (xq_flat > x_vec[-1])
                out[mask] = float(extrap)
            return out
        if method == "pchip":
            fn = sp_interpolate.PchipInterpolator(x_vec, y_col, extrapolate=True)
            out = np.asarray(fn(xq_flat), dtype=np.float64)
            if extrap is not None and extrap != "extrap":
                mask = (xq_flat < x_vec[0]) | (xq_flat > x_vec[-1])
                out[mask] = float(extrap)
            return out
        if method == "makima":
            fn = sp_interpolate.Akima1DInterpolator(x_vec, y_col, method="makima")
            out = np.asarray(fn(xq_flat, extrapolate=(extrap == "extrap")), dtype=np.float64)
            if extrap is not None and extrap != "extrap":
                mask = (xq_flat < x_vec[0]) | (xq_flat > x_vec[-1])
                out[mask] = float(extrap)
            return out
        kind = method if method in ("linear", "nearest", "previous", "next") else "linear"
        fill_val: Any = (
            "extrapolate"
            if extrap == "extrap"
            else (np.nan if extrap is None else float(extrap))
        )
        f_lin = sp_interpolate.interp1d(
            x_vec, y_col, kind=kind, bounds_error=False, fill_value=fill_val
        )
        return np.asarray(f_lin(xq_flat), dtype=np.float64)

    cols_out: list[NDArray[Any]] = []
    is_cplx = np.iscomplexobj(v_mat)
    for j in range(v_mat.shape[1]):
        if is_cplx:
            re_c = _interp_real_col(np.asarray(v_mat[:, j].real, dtype=np.float64))
            im_c = _interp_real_col(np.asarray(v_mat[:, j].imag, dtype=np.float64))
            cols_out.append(re_c + 1j * im_c)
        else:
            cols_out.append(_interp_real_col(np.asarray(v_mat[:, j], dtype=np.float64)))

    if v_mat.shape[1] == 1:
        return ml_array(cols_out[0].reshape(xq_shape, order="F"))
    stacked = np.column_stack(cols_out)
    return ml_array(stacked)


def interp2(*args: Any) -> NDArray[Any]:
    """MATLAB ``interp2(X, Y, V, Xq, Yq[, method][, extrapval])``."""
    method = "linear"
    extrapval: float = float(np.nan)
    num_args: list[Any] = []
    for a in args:
        if isinstance(a, str):
            method = a.lower()
        else:
            num_args.append(a)
    if len(num_args) >= 5:
        x_raw, y_raw, v_raw, xq_raw, yq_raw = num_args[:5]
        if len(num_args) >= 6:
            extrapval = float(np.real(ml_scalar(num_args[5])))
        x_arr = ml_array(x_raw)
        y_arr = ml_array(y_raw)
        v_arr = ml_array(v_raw)
        x_vec = (
            x_arr[0, :].astype(np.float64)
            if (x_arr.ndim == 2 and x_arr.shape[0] > 1 and x_arr.shape[1] > 1)
            else x_arr.ravel(order="F").astype(np.float64)
        )
        y_vec = (
            y_arr[:, 0].astype(np.float64)
            if (y_arr.ndim == 2 and y_arr.shape[0] > 1 and y_arr.shape[1] > 1)
            else y_arr.ravel(order="F").astype(np.float64)
        )
    elif len(num_args) >= 3:
        v_raw, xq_raw, yq_raw = num_args[:3]
        if len(num_args) >= 4:
            extrapval = float(np.real(ml_scalar(num_args[3])))
        v_arr = ml_array(v_raw)
        x_vec = np.arange(1, v_arr.shape[1] + 1, dtype=np.float64)
        y_vec = np.arange(1, v_arr.shape[0] + 1, dtype=np.float64)
    else:
        raise MatlabError(
            "MATLAB:interp2:NotEnoughInputs",
            "interp2 requires (V, Xq, Yq) or (X, Y, V, Xq, Yq).",
        )

    xq_arr = ml_array(xq_raw)
    yq_arr = ml_array(yq_raw)
    xq_b, yq_b = np.broadcast_arrays(xq_arr, yq_arr)
    out_shape = xq_b.shape
    pts = np.column_stack(
        [yq_b.ravel(order="F").astype(np.float64), xq_b.ravel(order="F").astype(np.float64)]
    )

    # Handle descending axes
    if y_vec.size > 1 and y_vec[0] > y_vec[-1]:
        y_vec = y_vec[::-1]
        v_arr = v_arr[::-1, :]
    if x_vec.size > 1 and x_vec[0] > x_vec[-1]:
        x_vec = x_vec[::-1]
        v_arr = v_arr[:, ::-1]

    sp_method = (
        "cubic"
        if method in ("cubic", "spline")
        else ("nearest" if method == "nearest" else "linear")
    )

    def _eval_real(mat: NDArray[np.float64]) -> NDArray[np.float64]:
        rgi = sp_interpolate.RegularGridInterpolator(
            (y_vec, x_vec),
            mat,
            method=sp_method,
            bounds_error=False,
            fill_value=extrapval,
        )
        return np.asarray(rgi(pts), dtype=np.float64).reshape(out_shape, order="F")

    if np.iscomplexobj(v_arr):
        res = _eval_real(np.asarray(v_arr.real, dtype=np.float64)) + 1j * _eval_real(
            np.asarray(v_arr.imag, dtype=np.float64)
        )
    else:
        res = _eval_real(np.asarray(v_arr, dtype=np.float64))
    return ml_array(res)


def interp3(*args: Any) -> NDArray[Any]:
    """MATLAB ``interp3(X, Y, Z, V, Xq, Yq, Zq[, method][, extrapval])``."""
    method = "linear"
    extrapval: float = float(np.nan)
    num_args: list[Any] = []
    for a in args:
        if isinstance(a, str):
            method = a.lower()
        else:
            num_args.append(a)
    if len(num_args) >= 7:
        x_raw, y_raw, z_raw, v_raw, xq_raw, yq_raw, zq_raw = num_args[:7]
        if len(num_args) >= 8:
            extrapval = float(np.real(ml_scalar(num_args[7])))
        x_arr = ml_array(x_raw)
        y_arr = ml_array(y_raw)
        z_arr = ml_array(z_raw)
        v_arr = ml_array(v_raw)
        if v_arr.ndim < 3:
            v_arr = v_arr.reshape(v_arr.shape + (1,) * (3 - v_arr.ndim))
        x_vec = (
            x_arr[0, :, 0].astype(np.float64)
            if x_arr.ndim >= 3
            else (
                x_arr[0, :].astype(np.float64)
                if (x_arr.ndim == 2 and x_arr.shape[0] > 1 and x_arr.shape[1] > 1)
                else x_arr.ravel(order="F").astype(np.float64)
            )
        )
        y_vec = (
            y_arr[:, 0, 0].astype(np.float64)
            if y_arr.ndim >= 3
            else (
                y_arr[:, 0].astype(np.float64)
                if (y_arr.ndim == 2 and y_arr.shape[0] > 1 and y_arr.shape[1] > 1)
                else y_arr.ravel(order="F").astype(np.float64)
            )
        )
        z_vec = (
            z_arr[0, 0, :].astype(np.float64)
            if z_arr.ndim >= 3
            else z_arr.ravel(order="F").astype(np.float64)
        )
    elif len(num_args) >= 4:
        v_raw, xq_raw, yq_raw, zq_raw = num_args[:4]
        if len(num_args) >= 5:
            extrapval = float(np.real(ml_scalar(num_args[4])))
        v_arr = ml_array(v_raw)
        if v_arr.ndim < 3:
            v_arr = v_arr.reshape(v_arr.shape + (1,) * (3 - v_arr.ndim))
        y_vec = np.arange(1, v_arr.shape[0] + 1, dtype=np.float64)
        x_vec = np.arange(1, v_arr.shape[1] + 1, dtype=np.float64)
        z_vec = np.arange(1, v_arr.shape[2] + 1, dtype=np.float64)
    else:
        raise MatlabError(
            "MATLAB:interp3:NotEnoughInputs",
            "interp3 requires (V, Xq, Yq, Zq) or (X, Y, Z, V, Xq, Yq, Zq).",
        )

    xq_arr = ml_array(xq_raw)
    yq_arr = ml_array(yq_raw)
    zq_arr = ml_array(zq_raw)
    xq_b, yq_b, zq_b = np.broadcast_arrays(xq_arr, yq_arr, zq_arr)
    out_shape = xq_b.shape
    pts = np.column_stack(
        [
            yq_b.ravel(order="F").astype(np.float64),
            xq_b.ravel(order="F").astype(np.float64),
            zq_b.ravel(order="F").astype(np.float64),
        ]
    )

    if y_vec.size > 1 and y_vec[0] > y_vec[-1]:
        y_vec = y_vec[::-1]
        v_arr = v_arr[::-1, :, :]
    if x_vec.size > 1 and x_vec[0] > x_vec[-1]:
        x_vec = x_vec[::-1]
        v_arr = v_arr[:, ::-1, :]
    if z_vec.size > 1 and z_vec[0] > z_vec[-1]:
        z_vec = z_vec[::-1]
        v_arr = v_arr[:, :, ::-1]

    sp_method = (
        "cubic"
        if method in ("cubic", "spline")
        else ("nearest" if method == "nearest" else "linear")
    )

    def _eval_real(vol: NDArray[np.float64]) -> NDArray[np.float64]:
        rgi = sp_interpolate.RegularGridInterpolator(
            (y_vec, x_vec, z_vec),
            vol,
            method=sp_method,
            bounds_error=False,
            fill_value=extrapval,
        )
        return np.asarray(rgi(pts), dtype=np.float64).reshape(out_shape, order="F")

    if np.iscomplexobj(v_arr):
        res = _eval_real(np.asarray(v_arr.real, dtype=np.float64)) + 1j * _eval_real(
            np.asarray(v_arr.imag, dtype=np.float64)
        )
    else:
        res = _eval_real(np.asarray(v_arr, dtype=np.float64))
    return ml_array(res)


def optimset(*args: Any) -> MatlabStruct:
    """MATLAB ``optimset('Name', Value, ...)`` options struct for optimization solvers."""
    canon = {
        "display": "Display",
        "tolx": "TolX",
        "tolfun": "TolFun",
        "maxiter": "MaxIter",
        "maxfunevals": "MaxFunEvals",
        "funvalcheck": "FunValCheck",
        "outputfcn": "OutputFcn",
        "plotfcns": "PlotFcns",
        "algorithm": "Algorithm",
    }
    opts: dict[str, Any] = {
        "Display": "notify",
        "TolX": ml_empty(),
        "TolFun": ml_empty(),
        "MaxIter": ml_empty(),
        "MaxFunEvals": ml_empty(),
    }
    i = 0
    if args and isinstance(args[0], MatlabStruct):
        opts.update(args[0].to_dict())
        i = 1
    while i + 1 < len(args):
        raw_k = str(args[i])
        key = canon.get(raw_k.lower(), raw_k)
        opts[key] = args[i + 1]
        i += 2
    return MatlabStruct(**opts)


def _extract_opt_float(options: Any, name: str, default: float) -> float:
    if isinstance(options, MatlabStruct) and name in options:
        val = getattr(options, name)
        arr = ml_array(val)
        if arr.size > 0 and np.isfinite(float(np.real(arr.flat[0]))):
            return float(np.real(arr.flat[0]))
    elif isinstance(options, dict) and name in options:
        arr = ml_array(options[name])
        if arr.size > 0 and np.isfinite(float(np.real(arr.flat[0]))):
            return float(np.real(arr.flat[0]))
    return default


def _extract_opt_int(options: Any, name: str, default: int | None) -> int | None:
    if isinstance(options, MatlabStruct) and name in options:
        val = getattr(options, name)
        arr = ml_array(val)
        if arr.size > 0 and np.isfinite(float(np.real(arr.flat[0]))):
            return int(np.real(arr.flat[0]))
    elif isinstance(options, dict) and name in options:
        arr = ml_array(options[name])
        if arr.size > 0 and np.isfinite(float(np.real(arr.flat[0]))):
            return int(np.real(arr.flat[0]))
    return default


def fzero(fun: Any, x0: Any, options: Any = None) -> Any:
    """MATLAB ``[x, fval, exitflag, output] = fzero(fun, x0[, options])``."""
    tolx = max(_extract_opt_float(options, "TolX", 2.0 * float(np.finfo(np.float64).eps)), 1e-15)
    f_evals = 0

    def _f(xv: float) -> float:
        nonlocal f_evals
        f_evals += 1
        with nargout_context(1):
            return float(np.real(ml_scalar(fun(ml_array(xv)))))

    x0_arr = ml_array(x0).ravel(order="F").astype(np.float64)
    exitflag = 1
    if x0_arr.size >= 2:
        a, b = float(x0_arr[0]), float(x0_arr[1])
        fa, fb = _f(a), _f(b)
        if fa == 0.0:
            root, fval = a, 0.0
        elif fb == 0.0:
            root, fval = b, 0.0
        elif fa * fb < 0.0:
            root = float(
                sp_optimize.brentq(
                    _f, a, b, xtol=tolx, rtol=4.0 * float(np.finfo(np.float64).eps)
                )
            )
            fval = _f(root)
        else:
            raise MatlabError(
                "MATLAB:fzero:ValuesAtEndPtsSameSign",
                "Function values at interval endpoints must differ in sign.",
            )
    else:
        x_start = float(x0_arr[0])
        fx = _f(x_start)
        if fx == 0.0:
            root, fval = x_start, 0.0
        else:
            dx = x_start / 50.0 if x_start != 0.0 else 1.0 / 50.0
            a, b = x_start, x_start
            fa, fb = fx, fx
            bracketed = False
            for _ in range(80):
                dx *= math.sqrt(2.0)
                a = x_start - dx
                fa = _f(a)
                if not np.isfinite(fa):
                    break
                if fa * fb <= 0.0:
                    bracketed = True
                    break
                b = x_start + dx
                fb = _f(b)
                if not np.isfinite(fb):
                    break
                if fa * fb <= 0.0:
                    bracketed = True
                    break
            if bracketed:
                if fa == 0.0:
                    root, fval = a, 0.0
                elif fb == 0.0:
                    root, fval = b, 0.0
                else:
                    root = float(
                        sp_optimize.brentq(
                            _f, a, b, xtol=tolx, rtol=4.0 * float(np.finfo(np.float64).eps)
                        )
                    )
                    fval = _f(root)
            else:
                x1_sec = x_start + (1e-4 if x_start == 0 else 1e-4 * x_start)
                res = sp_optimize.root_scalar(
                    _f, x0=x_start, x1=x1_sec, method="secant", xtol=tolx
                )
                root = float(res.root) if res.converged else float(np.nan)
                fval = _f(root) if np.isfinite(root) else float(np.nan)
                exitflag = 1 if res.converged else -3

    out_struct = MatlabStruct(funcCount=ml_array(f_evals), algorithm="brentq")
    return ml_return(ml_array(root), ml_array(fval), ml_array(exitflag), out_struct)


def fminbnd(fun: Any, x1: Any, x2: Any, options: Any = None) -> Any:
    """MATLAB ``[x, fval, exitflag, output] = fminbnd(fun, x1, x2[, options])``."""
    a = float(np.real(ml_scalar(x1)))
    b = float(np.real(ml_scalar(x2)))
    tolx = max(_extract_opt_float(options, "TolX", 1e-4), 1e-15)
    maxiter = _extract_opt_int(options, "MaxIter", 500) or 500

    def _f(xv: float) -> float:
        with nargout_context(1):
            return float(np.real(ml_scalar(fun(ml_array(xv)))))

    res = sp_optimize.minimize_scalar(
        _f, bounds=(a, b), method="bounded", options={"xatol": tolx, "maxiter": maxiter}
    )
    x_opt = float(res.x)
    fval = float(res.fun)
    exitflag = 1 if res.success else 0
    out_struct = MatlabStruct(
        iterations=ml_array(int(getattr(res, "nit", 0))),
        funcCount=ml_array(int(getattr(res, "nfev", 0))),
        algorithm="golden section search, parabolic interpolation",
    )
    return ml_return(ml_array(x_opt), ml_array(fval), ml_array(exitflag), out_struct)


def fminsearch(fun: Any, x0: Any, options: Any = None) -> Any:
    """MATLAB ``[x, fval, exitflag, output] = fminsearch(fun, x0[, options])`` (Nelder-Mead)."""
    x0_arr = ml_array(x0).astype(np.float64)
    orig_shape = x0_arr.shape
    x0_flat = x0_arr.ravel(order="F")
    n_vars = max(1, int(x0_flat.size))
    tolx = max(_extract_opt_float(options, "TolX", 1e-4), 1e-15)
    tolf = max(_extract_opt_float(options, "TolFun", 1e-4), 1e-15)
    maxiter = _extract_opt_int(options, "MaxIter", 200 * n_vars)
    maxfev = _extract_opt_int(options, "MaxFunEvals", 200 * n_vars)

    def _f(vec: NDArray[np.float64]) -> float:
        x_in = np.asarray(vec, dtype=np.float64).reshape(orig_shape, order="F")
        with nargout_context(1):
            return float(np.real(ml_scalar(fun(x_in))))

    res = sp_optimize.minimize(
        _f,
        x0_flat,
        method="Nelder-Mead",
        options={
            "xatol": tolx,
            "fatol": tolf,
            "maxiter": maxiter,
            "maxfev": maxfev,
            "adaptive": n_vars > 2,
        },
    )
    x_opt = np.asarray(res.x, dtype=np.float64).reshape(orig_shape, order="F")
    fval = float(res.fun)
    exitflag = 1 if res.success else 0
    out_struct = MatlabStruct(
        iterations=ml_array(int(res.nit)),
        funcCount=ml_array(int(res.nfev)),
        algorithm="Nelder-Mead simplex direct search",
    )
    return ml_return(ml_array(x_opt), ml_array(fval), ml_array(exitflag), out_struct)


# Marching Squares edge connectivity table (edges: 0=bottom, 1=right, 2=top, 3=left)
# Bit order: b0=(i,j), b1=(i,j+1), b2=(i+1,j+1), b3=(i+1,j)
_MS_SEGMENTS: dict[int, tuple[tuple[int, int], ...]] = {
    0: (),
    1: ((3, 0),),
    2: ((0, 1),),
    3: ((3, 1),),
    4: ((1, 2),),
    5: ((3, 2), (0, 1)),  # saddle (disambiguated by center value)
    6: ((0, 2),),
    7: ((3, 2),),
    8: ((2, 3),),
    9: ((2, 0),),
    10: ((0, 3), (2, 1)),  # saddle (disambiguated by center value)
    11: ((2, 1),),
    12: ((1, 3),),
    13: ((1, 0),),
    14: ((0, 3),),
    15: (),
}


def _contourc_single_level(
    x: NDArray[np.float64], y: NDArray[np.float64], z: NDArray[np.float64], level: float
) -> list[NDArray[np.float64]]:
    """Extract ordered contour polylines for a single scalar *level* using pure NumPy."""
    ny, nx = z.shape
    if ny < 2 or nx < 2:
        return []
    w = z - level
    # Nudge exact zeros slightly positive so contour crossings never degenerate onto vertices
    if np.any(w == 0.0):
        w = w.copy()
        w[w == 0.0] = 1e-300

    # Corner values for all (ny-1, nx-1) cells
    w00 = w[:-1, :-1]  # bottom-left  (iy, ix)
    w01 = w[:-1, 1:]   # bottom-right (iy, ix+1)
    w11 = w[1:, 1:]    # top-right    (iy+1, ix+1)
    w10 = w[1:, :-1]   # top-left     (iy+1, ix)

    code = (
        (w00 >= 0.0).astype(np.int32)
        | ((w01 >= 0.0).astype(np.int32) << 1)
        | ((w11 >= 0.0).astype(np.int32) << 2)
        | ((w10 >= 0.0).astype(np.int32) << 3)
    )
    active_iy, active_ix = np.nonzero((code != 0) & (code != 15))
    if active_iy.size == 0:
        return []

    # Build adjacency graph over canonical integer edge keys:
    # horizontal edge between (iy, ix) and (iy, ix+1) -> key = (0, iy, ix)
    # vertical   edge between (iy, ix) and (iy+1, ix) -> key = (1, iy, ix)
    # Pack key into a single Python int for fast dict lookups: ((etype * ny + iy) * nx + ix)
    stride_y = nx
    stride_t = ny * nx

    def _edge_point(iy: int, ix: int, edge: int) -> tuple[int, float, float]:
        if edge == 0:  # bottom: (iy, ix) -> (iy, ix+1)
            v0 = float(w[iy, ix])
            v1 = float(w[iy, ix + 1])
            t = v0 / (v0 - v1)
            px = float(x[ix] + t * (x[ix + 1] - x[ix]))
            py = float(y[iy])
            key = iy * stride_y + ix
            return key, px, py
        if edge == 2:  # top: (iy+1, ix) -> (iy+1, ix+1)
            v0 = float(w[iy + 1, ix])
            v1 = float(w[iy + 1, ix + 1])
            t = v0 / (v0 - v1)
            px = float(x[ix] + t * (x[ix + 1] - x[ix]))
            py = float(y[iy + 1])
            key = (iy + 1) * stride_y + ix
            return key, px, py
        if edge == 3:  # left: (iy, ix) -> (iy+1, ix)
            v0 = float(w[iy, ix])
            v1 = float(w[iy + 1, ix])
            t = v0 / (v0 - v1)
            px = float(x[ix])
            py = float(y[iy] + t * (y[iy + 1] - y[iy]))
            key = stride_t + iy * stride_y + ix
            return key, px, py
        # edge == 1: right: (iy, ix+1) -> (iy+1, ix+1)
        v0 = float(w[iy, ix + 1])
        v1 = float(w[iy + 1, ix + 1])
        t = v0 / (v0 - v1)
        px = float(x[ix + 1])
        py = float(y[iy] + t * (y[iy + 1] - y[iy]))
        key = stride_t + iy * stride_y + (ix + 1)
        return key, px, py

    coords: dict[int, tuple[float, float]] = {}
    adj: dict[int, list[int]] = {}

    for k_idx in range(active_iy.size):
        iy = int(active_iy[k_idx])
        ix = int(active_ix[k_idx])
        c = int(code[iy, ix])
        if c == 5:
            center = 0.25 * (
                float(w[iy, ix])
                + float(w[iy, ix + 1])
                + float(w[iy + 1, ix + 1])
                + float(w[iy + 1, ix])
            )
            segs: tuple[tuple[int, int], ...] = (
                ((3, 0), (1, 2)) if center < 0.0 else ((3, 2), (0, 1))
            )
        elif c == 10:
            center = 0.25 * (
                float(w[iy, ix])
                + float(w[iy, ix + 1])
                + float(w[iy + 1, ix + 1])
                + float(w[iy + 1, ix])
            )
            segs = ((0, 1), (2, 3)) if center < 0.0 else ((0, 3), (2, 1))
        else:
            segs = _MS_SEGMENTS[c]

        for e_a, e_b in segs:
            ka, xa, ya = _edge_point(iy, ix, e_a)
            kb, xb, yb = _edge_point(iy, ix, e_b)
            if ka not in coords:
                coords[ka] = (xa, ya)
            if kb not in coords:
                coords[kb] = (xb, yb)
            adj.setdefault(ka, []).append(kb)
            adj.setdefault(kb, []).append(ka)

    # Trace open polylines first (starting from degree-1 boundary nodes), then closed loops
    visited_edges: set[tuple[int, int]] = set()
    polylines: list[NDArray[np.float64]] = []

    def _edge_id(u: int, v: int) -> tuple[int, int]:
        return (u, v) if u < v else (v, u)

    def _trace_from(start: int) -> None:
        for nxt in adj[start]:
            eid = _edge_id(start, nxt)
            if eid in visited_edges:
                continue
            visited_edges.add(eid)
            chain = [start, nxt]
            cur = nxt
            while True:
                moved = False
                for cand in adj[cur]:
                    ceid = _edge_id(cur, cand)
                    if ceid not in visited_edges:
                        visited_edges.add(ceid)
                        chain.append(cand)
                        cur = cand
                        moved = True
                        break
                if not moved or cur == start:
                    break
            pts = np.empty((2, len(chain)), dtype=np.float64)
            for idx_p, node in enumerate(chain):
                px, py = coords[node]
                pts[0, idx_p] = px
                pts[1, idx_p] = py
            polylines.append(pts)

    for node, nbrs in adj.items():
        if len(nbrs) == 1:
            _trace_from(node)
    for node in adj:
        _trace_from(node)

    return polylines


def contourc(*args: Any) -> NDArray[np.float64]:
    """Pure-NumPy MATLAB ``C = contourc([x, y,] Z[, v_or_n])`` (Pyodide-safe, no matplotlib)."""
    if len(args) == 0:
        raise MatlabError("MATLAB:contourc:NotEnoughInputs", "contourc requires at least 1 input.")
    if len(args) == 1:
        z = np.asarray(ml_array(args[0]), dtype=np.float64)
        x = np.arange(1, z.shape[1] + 1, dtype=np.float64)
        y = np.arange(1, z.shape[0] + 1, dtype=np.float64)
        v_spec: Any = None
    elif len(args) == 2:
        z = np.asarray(ml_array(args[0]), dtype=np.float64)
        x = np.arange(1, z.shape[1] + 1, dtype=np.float64)
        y = np.arange(1, z.shape[0] + 1, dtype=np.float64)
        v_spec = args[1]
    elif len(args) == 3:
        x_in = ml_array(args[0])
        y_in = ml_array(args[1])
        z = np.asarray(ml_array(args[2]), dtype=np.float64)
        x = (
            x_in[0, :].astype(np.float64)
            if (x_in.ndim == 2 and x_in.shape[0] > 1 and x_in.shape[1] > 1)
            else x_in.ravel(order="F").astype(np.float64)
        )
        y = (
            y_in[:, 0].astype(np.float64)
            if (y_in.ndim == 2 and y_in.shape[0] > 1 and y_in.shape[1] > 1)
            else y_in.ravel(order="F").astype(np.float64)
        )
        v_spec = None
    else:
        x_in = ml_array(args[0])
        y_in = ml_array(args[1])
        z = np.asarray(ml_array(args[2]), dtype=np.float64)
        x = (
            x_in[0, :].astype(np.float64)
            if (x_in.ndim == 2 and x_in.shape[0] > 1 and x_in.shape[1] > 1)
            else x_in.ravel(order="F").astype(np.float64)
        )
        y = (
            y_in[:, 0].astype(np.float64)
            if (y_in.ndim == 2 and y_in.shape[0] > 1 and y_in.shape[1] > 1)
            else y_in.ravel(order="F").astype(np.float64)
        )
        v_spec = args[3]

    if z.size == 0 or not np.any(np.isfinite(z)):
        return np.zeros((2, 0), dtype=np.float64)

    zmin = float(np.nanmin(z))
    zmax = float(np.nanmax(z))
    if v_spec is None:
        levels = (
            np.linspace(zmin, zmax, 12)[1:-1] if zmax > zmin else np.array([], dtype=np.float64)
        )
    else:
        v_arr = ml_array(v_spec).ravel(order="F").astype(np.float64)
        if v_arr.size == 0:
            levels = np.array([], dtype=np.float64)
        elif v_arr.size == 1:
            n_lev = max(0, int(v_arr[0]))
            levels = (
                np.linspace(zmin, zmax, n_lev + 2)[1:-1]
                if (n_lev > 0 and zmax > zmin)
                else np.array([], dtype=np.float64)
            )
        elif v_arr.size == 2 and v_arr[0] == v_arr[1]:
            levels = np.array([float(v_arr[0])], dtype=np.float64)
        else:
            levels = v_arr

    blocks: list[NDArray[np.float64]] = []
    for lev in levels:
        lev_f = float(lev)
        if lev_f < zmin or lev_f > zmax:
            continue
        lines = _contourc_single_level(x, y, z, lev_f)
        for pts in lines:
            hdr = np.array([[lev_f], [float(pts.shape[1])]], dtype=np.float64)
            blocks.append(hdr)
            blocks.append(pts)

    if not blocks:
        return np.zeros((2, 0), dtype=np.float64)
    return np.hstack(blocks)


def dct(x: Any, n: Any = None) -> NDArray[Any]:
    a = ml_array(x)
    axis = 0 if a.shape[0] > 1 else 1
    n_int = ml_int(n) if n is not None else None
    return np.asarray(sp_dct(a, type=2, n=n_int, axis=axis, norm="ortho"))


def idct(x: Any, n: Any = None) -> NDArray[Any]:
    a = ml_array(x)
    axis = 0 if a.shape[0] > 1 else 1
    n_int = ml_int(n) if n is not None else None
    return np.asarray(sp_idct(a, type=2, n=n_int, axis=axis, norm="ortho"))


def fftshift(x: Any, dim: Any = None) -> Any:
    if sp_sparse.issparse(x):
        m, n = x.shape
        x_csc = x.tocsc()
        if dim is not None:
            axis = ml_int(dim) - 1
            if axis == 0:
                ridx = np.fft.fftshift(np.arange(m, dtype=np.int32))
                return x_csc[ridx, :].tocsc()
            if axis == 1:
                cidx = np.fft.fftshift(np.arange(n, dtype=np.int32))
                return x_csc[:, cidx].tocsc()
            return x_csc.copy()
        ridx = np.fft.fftshift(np.arange(m, dtype=np.int32))
        cidx = np.fft.fftshift(np.arange(n, dtype=np.int32))
        return x_csc[ridx, :][:, cidx].tocsc()
    a = ml_array(x)
    if dim is not None:
        axis = ml_int(dim) - 1
        if axis >= a.ndim:
            return a.copy()
        return np.asarray(np.fft.fftshift(a, axes=axis))
    return np.asarray(np.fft.fftshift(a))


def ifftshift(x: Any, dim: Any = None) -> Any:
    if sp_sparse.issparse(x):
        m, n = x.shape
        x_csc = x.tocsc()
        if dim is not None:
            axis = ml_int(dim) - 1
            if axis == 0:
                ridx = np.fft.ifftshift(np.arange(m, dtype=np.int32))
                return x_csc[ridx, :].tocsc()
            if axis == 1:
                cidx = np.fft.ifftshift(np.arange(n, dtype=np.int32))
                return x_csc[:, cidx].tocsc()
            return x_csc.copy()
        ridx = np.fft.ifftshift(np.arange(m, dtype=np.int32))
        cidx = np.fft.ifftshift(np.arange(n, dtype=np.int32))
        return x_csc[ridx, :][:, cidx].tocsc()
    a = ml_array(x)
    if dim is not None:
        axis = ml_int(dim) - 1
        if axis >= a.ndim:
            return a.copy()
        return np.asarray(np.fft.ifftshift(a, axes=axis))
    return np.asarray(np.fft.ifftshift(a))


# =========================================================================
# ODE Solver Bridges (scipy.integrate.solve_ivp)
# =========================================================================


_TIC_STACK: list[float] = []


def tic() -> float:
    t = time.perf_counter()
    _TIC_STACK.append(t)
    return t


def toc(t_start: Any = None) -> NDArray[np.float64]:
    now = time.perf_counter()
    if t_start is not None:
        return ml_array(now - float(ml_scalar(t_start)))
    start = _TIC_STACK[-1] if _TIC_STACK else now
    return ml_array(now - start)


def odeset(*args: Any) -> MatlabStruct:
    _canon = {
        "reltol": "RelTol",
        "abstol": "AbsTol",
        "events": "Events",
        "maxstep": "MaxStep",
        "initialstep": "InitialStep",
        "jacobian": "Jacobian",
        "mass": "Mass",
        "vectorized": "Vectorized",
        "stats": "Stats",
        "outputfcn": "OutputFcn",
    }
    opts: dict[str, Any] = {
        "AbsTol": ml_empty(),
        "RelTol": ml_empty(),
        "Events": ml_empty(),
        "MaxStep": ml_empty(),
        "InitialStep": ml_empty(),
        "Jacobian": ml_empty(),
        "Mass": ml_empty(),
        "OutputFcn": ml_empty(),
        "Stats": ml_empty(),
        "Vectorized": ml_empty(),
    }
    i = 0
    if args and isinstance(args[0], MatlabStruct):
        opts.update(args[0].to_dict())
        i = 1
    while i + 1 < len(args):
        raw_key = str(args[i])
        key = _canon.get(raw_key.lower(), raw_key)
        opts[key] = args[i + 1]
        i += 2
    return MatlabStruct(**opts)


def _run_ode_ivp(
    method: str,
    odefun: Callable[[Any, Any], Any],
    tspan: Any,
    y0: Any,
    options: MatlabStruct | None = None,
) -> Any:
    ts = ml_array(tspan).ravel(order="F").astype(np.float64)
    y0_vec = ml_array(y0).ravel(order="F")
    t_span = (float(ts[0]), float(ts[-1]))
    t_eval = ts if ts.size > 2 else None

    rtol = 1e-3
    atol = 1e-6
    events_fn: Any = None
    if options is not None:
        if "RelTol" in options and options.RelTol is not None:
            rt_arr = ml_array(options.RelTol)
            if rt_arr.size > 0:
                rtol = float(ml_scalar(rt_arr))
        if "AbsTol" in options and options.AbsTol is not None:
            at_arr = ml_array(options.AbsTol)
            if at_arr.size > 0:
                atol = float(ml_scalar(at_arr))
        if "Events" in options and callable(options.Events):
            events_fn = options.Events

    t0_val, t1_val = t_span
    t0_in = float(np.nextafter(t0_val, t1_val)) if t0_val != t1_val else t0_val
    t1_in = float(np.nextafter(t1_val, t0_val)) if t0_val != t1_val else t1_val

    def _rhs(t: float, y: NDArray[Any]) -> NDArray[Any]:
        # Evaluate right/left interior limits at exact subinterval endpoints so piecewise
        # forcing functions with jump pointValues at breakpoints don't stall adaptive RK steps.
        t_eval_pt = t0_in if t == t0_val else (t1_in if t == t1_val else t)
        res = odefun(ml_array(t_eval_pt), y.reshape((-1, 1)))
        return ml_array(res).ravel(order="F")

    # Promote y0 to complex if RHS produces complex values at t0
    if not np.iscomplexobj(y0_vec):
        try:
            probe0 = _rhs(t0_val, y0_vec)
            if np.iscomplexobj(probe0):
                y0_vec = y0_vec.astype(np.complex128)
        except Exception:
            pass

    sp_events: list[Any] | None = None
    if events_fn is not None:
        # Probe event count & terminal/direction metadata once at (t0, y0)
        try:
            with nargout_context(3):
                ev_v0, ev_term, ev_dir = events_fn(ml_array(t0_val), y0_vec.reshape((-1, 1)))
            n_ev = int(ml_array(ev_v0).size)
            term_arr = ml_array(ev_term).ravel(order="F")
            dir_arr = ml_array(ev_dir).ravel(order="F")
            sp_events = []
            for ev_idx in range(n_ev):
                def _make_ev(idx: int = ev_idx) -> Any:
                    def _ev(t: float, y: NDArray[Any]) -> float:
                        with nargout_context(3):
                            ev_v, _, _ = events_fn(ml_array(t), y.reshape((-1, 1)))
                        return float(np.real(ml_array(ev_v).ravel(order="F")[idx]))

                    _ev.terminal = bool(term_arr[idx]) if idx < term_arr.size else False  # type: ignore[attr-defined]
                    _ev.direction = float(dir_arr[idx]) if idx < dir_arr.size else 0.0  # type: ignore[attr-defined]
                    return _ev

                sp_events.append(_make_ev(ev_idx))
        except Exception:
            sp_events = None

    sol = sp_integrate.solve_ivp(
        _rhs,
        t_span,
        y0_vec,
        method=method,
        t_eval=t_eval,
        rtol=rtol,
        atol=atol,
        dense_output=(nargout() <= 1),
        events=sp_events,
    )
    t_col = sol.t.reshape((-1, 1))
    y_mat = sol.y.T.copy()
    if nargout() <= 1:
        xe_list: list[float] = []
        ye_list: list[NDArray[Any]] = []
        ie_list: list[float] = []
        if sol.t_events is not None:
            for ev_i, t_ev in enumerate(sol.t_events):
                for j_ev in range(len(t_ev)):
                    if abs(float(t_ev[j_ev]) - t0_val) <= 1e-13:
                        continue
                    xe_list.append(float(t_ev[j_ev]))
                    if sol.y_events is not None:
                        ye_list.append(np.asarray(sol.y_events[ev_i][j_ev]).ravel())
                    ie_list.append(float(ev_i + 1))
        xe_arr = np.array([xe_list], dtype=np.float64) if xe_list else ml_empty()
        ye_arr = np.column_stack(ye_list) if ye_list else ml_empty()
        ie_arr = np.array([ie_list], dtype=np.float64) if ie_list else ml_empty()
        return MatlabStruct(
            x=sol.t.reshape((1, -1)),
            y=sol.y.copy(),
            solver=method,
            sol=sol,
            xe=xe_arr,
            ye=ye_arr,
            ie=ie_arr,
            extdata=MatlabStruct(options=options if options is not None else MatlabStruct()),
        )
    return ml_return(t_col, y_mat)


def deval(sol: Any, x: Any) -> NDArray[Any]:
    """MATLAB ``deval(sol, x)`` evaluating a SciPy ``solve_ivp`` dense solution."""
    x_arr = ml_array(x).ravel(order="F").astype(np.float64)
    if (
        isinstance(sol, MatlabStruct)
        and "sol" in sol
        and sol.sol is not None
        and sol.sol.sol is not None
    ):
        vals = np.asarray(sol.sol.sol(x_arr))
        if vals.ndim == 1:
            vals = vals.reshape((1, -1))
        return vals
    # Fallback: linear interpolation on sol.x, sol.y
    tx = ml_array(sol.x).ravel(order="F")
    ty = ml_array(sol.y)
    rows = [np.interp(x_arr, tx, ty[i, :]) for i in range(ty.shape[0])]
    return np.asarray(rows, dtype=np.float64)


def ishold(*_args: Any) -> NDArray[np.bool_]:
    """MATLAB ``ishold`` plotting-state predicate (headless default: false)."""
    return np.array([[False]], dtype=np.bool_)


def _plot_noop(*_args: Any, **_kwargs: Any) -> None:
    return None


plot = _plot_noop
hold = _plot_noop
axis = _plot_noop
xlim = _plot_noop
ylim = _plot_noop
grid = _plot_noop
title = _plot_noop
xlabel = _plot_noop
ylabel = _plot_noop
legend = _plot_noop
subplot = _plot_noop
figure = _plot_noop
clf = _plot_noop
shg = _plot_noop
drawnow = _plot_noop


def ode45(odefun: Any, *args: Any) -> Any:
    ok, res = _obj_dispatch("ode45", (odefun, *args))
    if ok:
        return res
    tspan = args[0]
    y0 = args[1]
    options = args[2] if len(args) >= 3 else None
    return _run_ode_ivp("RK45", odefun, tspan, y0, options)


def ode23(odefun: Any, *args: Any) -> Any:
    ok, res = _obj_dispatch("ode23", (odefun, *args))
    if ok:
        return res
    tspan = args[0]
    y0 = args[1]
    options = args[2] if len(args) >= 3 else None
    return _run_ode_ivp("RK23", odefun, tspan, y0, options)


def ode113(odefun: Any, *args: Any) -> Any:
    ok, res = _obj_dispatch("ode113", (odefun, *args))
    if ok:
        return res
    tspan = args[0]
    y0 = args[1]
    options = args[2] if len(args) >= 3 else None
    return _run_ode_ivp("DOP853", odefun, tspan, y0, options)


def ode15s(odefun: Any, *args: Any) -> Any:
    ok, res = _obj_dispatch("ode15s", (odefun, *args))
    if ok:
        return res
    tspan = args[0]
    y0 = args[1]
    options = args[2] if len(args) >= 3 else None
    return _run_ode_ivp("Radau", odefun, tspan, y0, options)


def ode78(odefun: Any, tspan: Any, y0: Any, options: Any = None) -> Any:
    return _run_ode_ivp("DOP853", odefun, tspan, y0, options)


def ode89(odefun: Any, tspan: Any, y0: Any, options: Any = None) -> Any:
    return _run_ode_ivp("DOP853", odefun, tspan, y0, options)
