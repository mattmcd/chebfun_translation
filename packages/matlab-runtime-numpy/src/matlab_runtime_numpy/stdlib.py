"""Expanded MATLAB standard library shims on pure NumPy/SciPy (Pyodide-safe)."""

from __future__ import annotations

import builtins as _py_builtins
import math
from collections.abc import Callable
from typing import Any

import numpy as np
from numpy.typing import NDArray
from scipy import integrate as sp_integrate
from scipy import linalg as sp_linalg
from scipy import signal as sp_signal
from scipy import sparse as sp_sparse
from scipy import special as sp_special
from scipy.fft import dct as sp_dct
from scipy.fft import idct as sp_idct
from scipy.sparse import linalg as sp_sparse_linalg

from matlab_runtime_numpy.array import (
    ml_array,
    ml_empty,
    ml_int,
    ml_scalar,
)
from matlab_runtime_numpy.context import (
    MatlabError,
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
        return tuple(_py_builtins.max(0, ml_int(v)) for v in a.ravel(order="F"))
    return tuple(_py_builtins.max(0, ml_int(a)) for a in filtered)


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


def isequal(*args: Any) -> NDArray[np.bool_]:
    if len(args) < 2:
        return np.array([[True]], dtype=np.bool_)
    ok, res = _obj_dispatch("isequal", args)
    if ok:
        return np.array([[bool(ml_scalar(res))]], dtype=np.bool_)
    first = args[0]
    for other in args[1:]:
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


def func2str(fn: Any) -> str:
    if isinstance(fn, str):
        return fn
    return getattr(fn, "__name__", str(fn))


def str2func(name: str) -> Any:
    import importlib

    import matlab_runtime_numpy as ml

    sname = str(name).strip()
    if sname.startswith("@"):
        return eval_(sname)
    if hasattr(ml, sname):
        return getattr(ml, sname)
    # Resolve translated Chebfun classes/functions if chebfun_target is installed
    for mod_path in (
        f"chebfun_target.translated.{sname}._class",
        f"chebfun_target.translated.{sname}",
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


def strncmp(a: Any, b: Any, n: Any) -> NDArray[np.bool_]:
    k = ml_int(n)
    return np.array([[str(a)[:k] == str(b)[:k]]], dtype=np.bool_)


def strncmpi(a: Any, b: Any, n: Any) -> NDArray[np.bool_]:
    k = ml_int(n)
    return np.array([[str(a)[:k].lower() == str(b)[:k].lower()]], dtype=np.bool_)


def lower(s: Any) -> str:
    return str(s).lower()


def upper(s: Any) -> str:
    return str(s).upper()


def strrep(s: Any, old: Any, new: Any) -> str:
    return str(s).replace(str(old), str(new))


def strcat(*args: Any) -> str:
    return "".join(str(a) for a in args)


def num2str(x: Any, *_args: Any) -> str:
    a = ml_array(x)
    if a.size == 1:
        return f"{ml_scalar(a):g}"
    return str(a)


def int2str(x: Any) -> str:
    return str(ml_int(x))


def strtrim(s: Any) -> str:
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
    uniform = True
    cell_args: list[Any] = []
    i = 0
    while i < len(args):
        if isinstance(args[i], str) and args[i].lower() == "uniformoutput" and i + 1 < len(args):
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
    rows_2d = c0 if (c0 and isinstance(c0[0], list)) else [c0]
    nrows = len(rows_2d)
    ncols = len(rows_2d[0]) if nrows else 0

    out_rows: list[list[Any]] = []
    for r in range(nrows):
        out_row: list[Any] = []
        for c in range(ncols):
            elem_args = [
                (ca if (ca and isinstance(ca[0], list)) else [ca])[r][c] for ca in cell_args
            ]
            out_row.append(fn_callable(*elem_args))
        out_rows.append(out_row)

    if not uniform:
        return out_rows
    if nrows == 0 or ncols == 0:
        return ml_empty()
    scalars = [[ml_scalar(v) for v in row] for row in out_rows]
    return np.array(scalars)


def arrayfun(fn: Callable[..., Any], *args: Any) -> Any:
    """MATLAB ``arrayfun(func, A, ..., 'UniformOutput', true/false)``."""
    uniform = True
    arr_args: list[NDArray[Any]] = []
    i = 0
    while i < len(args):
        if isinstance(args[i], str) and args[i].lower() == "uniformoutput" and i + 1 < len(args):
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
            elem_args = [ml_array(a[r, c]) for a in arr_args]
            out_row.append(fn(*elem_args))
        out_rows.append(out_row)
    if not uniform:
        return out_rows
    return np.array([[ml_scalar(v) for v in row] for row in out_rows])


def cat(dim: Any, *arrays: Any) -> Any:
    d = ml_int(dim) - 1
    owner = ml_find_method_owner("horzcat" if d == 1 else "vertcat", arrays)
    if owner is not None:
        cls, attr = owner
        return getattr(cls, attr)(*arrays)
    arrs = [
        ml_array(a)
        for a in arrays
        if not (ml_array(a).size == 0 and ml_array(a).shape == (0, 0))
    ]
    if not arrs:
        return ml_empty()
    max_ndim = _py_builtins.max(d + 1, _py_builtins.max(a.ndim for a in arrs))
    padded = [a.reshape(a.shape + (1,) * (max_ndim - a.ndim)) for a in arrs]
    return np.concatenate(padded, axis=d)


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
    dims = tuple(ml_int(d) for d in ml_array(sz).ravel(order="F"))
    idx_arrays = [np.rint(ml_array(s)).astype(np.intp) - 1 for s in subs]
    lin = np.ravel_multi_index(tuple(idx_arrays), dims, order="F") + 1
    return ml_array(lin.astype(np.float64))


def ind2sub(sz: Any, ind: Any) -> Any:
    dims = tuple(ml_int(d) for d in ml_array(sz).ravel(order="F"))
    lin = np.rint(ml_array(ind)).astype(np.intp) - 1
    subs = np.unravel_index(lin, dims, order="F")
    outs = tuple(ml_array((s + 1).astype(np.float64)) for s in subs)
    return ml_return(*outs)


def ndgrid(*vecs: Any) -> Any:
    arrs = [ml_array(v).ravel(order="F") for v in vecs]
    if len(arrs) == 1:
        arrs = [arrs[0], arrs[0]]
    grids = np.meshgrid(*arrs, indexing="ij")
    return ml_return(*(ml_array(g) for g in grids))


def meshgrid(*vecs: Any) -> Any:
    arrs = [ml_array(v).ravel(order="F") for v in vecs]
    if len(arrs) == 1:
        arrs = [arrs[0], arrs[0]]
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
        return np.asarray(sp_linalg.toeplitz(cc))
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
        return np.roll(arr, ml_int(k), axis=ml_int(dim) - 1)
    k_arr = ml_array(k).ravel(order="F")
    if k_arr.size == 1:
        axis = 0 if arr.shape[0] > 1 else 1
        return np.roll(arr, ml_int(k_arr[0]), axis=axis)
    out = arr
    for axis_i, shift in enumerate(k_arr):
        if axis_i < out.ndim:
            out = np.roll(out, ml_int(shift), axis=axis_i)
    return out


def permute(a: Any, order: Any) -> Any:
    ok, res = _obj_dispatch("permute", (a, order))
    if ok:
        return res
    arr = ml_array(a)
    axes = [ml_int(o) - 1 for o in ml_array(order).ravel(order="F")]
    while arr.ndim < len(axes):
        arr = arr[..., np.newaxis]
    return np.transpose(arr, axes=axes)


def ipermute(a: Any, order: Any) -> Any:
    axes = [ml_int(o) - 1 for o in ml_array(order).ravel(order="F")]
    inv_axes = [0] * len(axes)
    for i, ax in enumerate(axes):
        inv_axes[ax] = i + 1
    return permute(a, inv_axes)


def squeeze(a: Any) -> NDArray[Any]:
    arr = ml_array(a)
    if arr.ndim <= 2:
        return arr
    return ml_array(np.squeeze(arr))


def rot90(a: Any, k: Any = 1) -> NDArray[Any]:
    return np.rot90(ml_array(a), k=ml_int(k)).copy()


def shiftdim(a: Any, n: Any = None) -> Any:
    arr = ml_array(a)
    if n is not None:
        nn = ml_int(n)
        if nn > 0:
            axes = list(range(nn, arr.ndim)) + list(range(nn))
            return np.transpose(arr, axes)
        if nn < 0:
            return arr.reshape((1,) * (-nn) + arr.shape)
        return arr
    leading = 0
    for s in arr.shape:
        if s == 1:
            leading += 1
        else:
            break
    out = arr.reshape(arr.shape[leading:]) if leading < arr.ndim else arr
    return ml_return(ml_array(out), ml_array(float(leading)))


def cumprod(x: Any, *args: Any) -> Any:
    ok, res = _obj_dispatch("cumprod", (x, *args))
    if ok:
        return res
    dim = args[0] if args else None
    a = ml_array(x)
    axis = ml_int(dim) - 1 if dim is not None else (0 if a.shape[0] > 1 else 1)
    return np.asarray(np.cumprod(a, axis=axis))


def median(x: Any, dim: Any = None) -> NDArray[Any]:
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


def vectorize(expr: Any) -> Any:
    """MATLAB ``vectorize(expr)`` converts ``*``, ``/``, ``^`` to elementwise ops."""
    if not isinstance(expr, str):
        return expr
    import re

    s = re.sub(r"(?<!\.)\*", ".*", expr)
    s = re.sub(r"(?<!\.)/", "./", s)
    s = re.sub(r"(?<!\.)\^", ".^", s)
    return s


def inline(expr: Any, *arg_names: Any) -> Callable[..., Any]:
    """MATLAB ``inline(expr[, arg1, ...])`` safe mathematical expression compiler."""
    import ast
    import re

    src = str(expr).strip()
    # Replace MATLAB operators with Python operators
    py_src = (
        src.replace(".^", "**")
        .replace("^", "**")
        .replace(".*", "*")
        .replace("./", "/")
    )
    py_src = re.sub(r"\b(\d+(?:\.\d*)?)i\b", r"\1j", py_src)
    tree = ast.parse(py_src, mode="eval")
    import matlab_runtime_numpy as ml

    if arg_names:
        params = [str(a) for a in arg_names]
    else:
        # Infer free variables (MATLAB alphabetical order, x first if present)
        used: set[str] = set()
        for node in ast.walk(tree):
            if (
                isinstance(node, ast.Name)
                and not hasattr(ml, node.id)
                and node.id not in ("i", "j", "pi")
            ):
                used.add(node.id)
        params = sorted(used) if used else ["x"]

    def _eval_ast(node: ast.AST, env: dict[str, Any]) -> Any:
        if isinstance(node, ast.Expression):
            return _eval_ast(node.body, env)
        if isinstance(node, ast.Constant):
            return node.value
        if isinstance(node, ast.Name):
            if node.id in env:
                return env[node.id]
            if node.id in ("i", "j"):
                return 1j
            if hasattr(ml, node.id):
                return getattr(ml, node.id)
            msg = f"inline: unknown symbol {node.id!r}"
            raise NameError(msg)
        if isinstance(node, ast.UnaryOp):
            v = _eval_ast(node.operand, env)
            if isinstance(node.op, ast.UAdd):
                return ml.ml_pos(v)
            if isinstance(node.op, ast.USub):
                return ml.ml_neg(v)
        if isinstance(node, ast.BinOp):
            lhs = _eval_ast(node.left, env)
            rhs = _eval_ast(node.right, env)
            if isinstance(node.op, ast.Add):
                return ml.ml_add(lhs, rhs)
            if isinstance(node.op, ast.Sub):
                return ml.ml_sub(lhs, rhs)
            if isinstance(node.op, ast.Mult):
                return ml.ml_times(lhs, rhs)
            if isinstance(node.op, ast.Div):
                return ml.ml_rdivide(lhs, rhs)
            if isinstance(node.op, ast.Pow):
                return ml.ml_power(lhs, rhs)
        if isinstance(node, ast.Call):
            fn = _eval_ast(node.func, env)
            cargs = [_eval_ast(a, env) for a in node.args]
            return fn(*cargs)
        msg = f"Unsupported expression in inline: {src!r}"
        raise ValueError(msg)

    def _compiled(*call_args: Any) -> Any:
        env = dict(zip(params, call_args, strict=False))
        return _eval_ast(tree, env)

    _compiled.__name__ = src
    return _compiled


def eval_(expr: Any) -> Any:
    """Safe MATLAB ``eval`` for anonymous functions, ``@func`` handles, and math expressions."""
    import re

    s = str(expr).strip().rstrip(";")
    if not s:
        return None
    m_fh = re.match(r"^@\s*([A-Za-z_]\w*)$", s)
    if m_fh:
        return str2func(m_fh.group(1))
    m = re.match(r"^@\s*\(([^)]*)\)\s*(.+)$", s, flags=re.DOTALL)
    if m:
        params = [p.strip() for p in m.group(1).split(",") if p.strip()]
        body = m.group(2).strip()
        return inline(body, *params)
    fn = inline(s)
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
        return np.array([[sname in obj.__dict__]], dtype=np.bool_)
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


def dot(a: Any, b: Any, dim: Any = None) -> NDArray[Any]:
    aa, bb = ml_array(a), ml_array(b)
    axis = ml_int(dim) - 1 if dim is not None else (0 if aa.shape[0] > 1 else 1)
    return ml_array(np.sum(np.conj(aa) * bb, axis=axis, keepdims=True))


def cross(a: Any, b: Any, dim: Any = None) -> NDArray[Any]:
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


def eig(a: Any, b: Any = None) -> Any:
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
    aa = full(a)
    p, l_mat, u_mat = sp_linalg.lu(aa)
    if nargout() <= 1:
        return ml_array(u_mat)
    if nargout() == 2:
        return ml_return(ml_array(p @ l_mat), ml_array(u_mat))
    return ml_return(ml_array(l_mat), ml_array(u_mat), ml_array(p.T))


def chol(a: Any, uplo: str = "upper") -> Any:
    lower = str(uplo).lower() == "lower"
    try:
        r = sp_linalg.cholesky(full(a), lower=lower)
        if nargout() <= 1:
            return ml_array(r)
        return ml_return(ml_array(r), ml_array(0.0))
    except sp_linalg.LinAlgError:
        if nargout() > 1:
            return ml_return(ml_empty(), ml_array(1.0))
        raise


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


def det(a: Any) -> NDArray[Any]:
    return ml_array(sp_linalg.det(full(a)))


def trace(a: Any) -> NDArray[Any]:
    return ml_array(np.trace(full(a)))


def inv(a: Any, *args: Any) -> Any:
    ok, res = _obj_dispatch("inv", (a, *args))
    if ok:
        return res
    return ml_array(sp_linalg.inv(full(a)))


def expm(a: Any) -> Any:
    ok, res = _obj_dispatch("expm", (a,))
    if ok:
        return res
    return ml_array(sp_linalg.expm(full(a)))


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


def fftshift(x: Any, dim: Any = None) -> NDArray[Any]:
    a = ml_array(x)
    axes = ml_int(dim) - 1 if dim is not None else None
    return np.asarray(np.fft.fftshift(a, axes=axes))


def ifftshift(x: Any, dim: Any = None) -> NDArray[Any]:
    a = ml_array(x)
    axes = ml_int(dim) - 1 if dim is not None else None
    return np.asarray(np.fft.ifftshift(a, axes=axes))


# =========================================================================
# ODE Solver Bridges (scipy.integrate.solve_ivp)
# =========================================================================


def odeset(*args: Any) -> MatlabStruct:
    opts: dict[str, Any] = {}
    i = 0
    if args and isinstance(args[0], MatlabStruct):
        opts.update(args[0].to_dict())
        i = 1
    while i + 1 < len(args):
        opts[str(args[i])] = args[i + 1]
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
    if options is not None:
        if "RelTol" in options and options.RelTol is not None:
            rtol = float(ml_scalar(options.RelTol))
        if "AbsTol" in options and options.AbsTol is not None:
            atol = float(ml_scalar(options.AbsTol))

    def _rhs(t: float, y: NDArray[Any]) -> NDArray[Any]:
        res = odefun(ml_array(t), y.reshape((-1, 1)))
        return ml_array(res).ravel(order="F")

    sol = sp_integrate.solve_ivp(
        _rhs,
        t_span,
        y0_vec,
        method=method,
        t_eval=t_eval,
        rtol=rtol,
        atol=atol,
        dense_output=(nargout() <= 1),
    )
    t_col = sol.t.reshape((-1, 1))
    y_mat = sol.y.T.copy()
    if nargout() <= 1:
        return MatlabStruct(x=sol.t.reshape((1, -1)), y=sol.y.copy(), solver=method, sol=sol)
    return ml_return(t_col, y_mat)


def ode45(odefun: Any, tspan: Any, y0: Any, options: Any = None) -> Any:
    return _run_ode_ivp("RK45", odefun, tspan, y0, options)


def ode23(odefun: Any, tspan: Any, y0: Any, options: Any = None) -> Any:
    return _run_ode_ivp("RK23", odefun, tspan, y0, options)


def ode113(odefun: Any, tspan: Any, y0: Any, options: Any = None) -> Any:
    return _run_ode_ivp("DOP853", odefun, tspan, y0, options)


def ode15s(odefun: Any, tspan: Any, y0: Any, options: Any = None) -> Any:
    return _run_ode_ivp("Radau", odefun, tspan, y0, options)
