"""MATLAB builtin shims mapped to NumPy and SciPy."""

from __future__ import annotations

import builtins as _py_builtins
import warnings
from collections.abc import Callable
from typing import Any

import numpy as np
from numpy.typing import NDArray
from scipy import linalg as sp_linalg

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
    ml_return,
    nargout,
)

# Constants
pi: float = float(np.pi)
eps: float = float(np.finfo(np.float64).eps)
inf: float = float(np.inf)
Inf: float = float(np.inf)
nan: float = float(np.nan)
NaN: float = float(np.nan)
true: NDArray[np.bool_] = np.array([[True]], dtype=np.bool_)
false: NDArray[np.bool_] = np.array([[False]], dtype=np.bool_)


def _first_nonsingleton_axis(a: NDArray[Any]) -> int:
    for axis, dim in enumerate(a.shape):
        if dim != 1:
            return axis
    return 0


# =========================================================================
# Spectral & Linear Algebra Builtins
# =========================================================================


def fft(x: Any, n: Any = None, dim: Any = None) -> NDArray[Any]:
    """MATLAB ``fft(X, N, DIM)`` operating along the first non-singleton axis by default."""
    a = ml_array(x)
    axis = ml_int(dim) - 1 if dim is not None else _first_nonsingleton_axis(a)
    n_int = ml_int(n) if n is not None and ml_array(n).size > 0 else None
    return np.asarray(np.fft.fft(a, n=n_int, axis=axis))


def ifft(x: Any, n: Any = None, dim: Any = None) -> NDArray[Any]:
    """MATLAB ``ifft(X, N, DIM)`` operating along the first non-singleton axis by default."""
    a = ml_array(x)
    axis = ml_int(dim) - 1 if dim is not None else _first_nonsingleton_axis(a)
    n_int = ml_int(n) if n is not None and ml_array(n).size > 0 else None
    res = np.asarray(np.fft.ifft(a, n=n_int, axis=axis))
    # Preserve real dtype when MATLAB ifft of conjugate-symmetric data is real (within eps)
    if np.iscomplexobj(res) and np.all(
        np.abs(res.imag) <= 1e-15 * np.maximum(1.0, np.abs(res.real))
    ):
        return res.real.copy()
    return res


def linsolve(a: Any, b: Any, opts: Any = None) -> Any:
    """MATLAB ``linsolve(A, B)`` mapped to ``scipy.linalg.solve``."""
    aa, bb = ml_array(a), ml_array(b)
    sol = ml_array(sp_linalg.solve(aa, bb))
    if nargout() > 1:
        rcond = float(1.0 / np.linalg.cond(aa))
        return ml_return(sol, ml_array(rcond))
    return sol


def qr(a: Any, *args: Any) -> Any:
    """MATLAB ``qr(A)`` / ``qr(A, 0)`` / ``[Q, R, E] = qr(A, ...)`` via ``scipy.linalg.qr``."""
    if isinstance(a, MatlabObject) and hasattr(a, "qr"):
        return a.qr(*args)
    mode = args[0] if args else None
    aa = ml_array(a)
    econ = mode is not None and (
        (isinstance(mode, str) and mode.lower() in ("econ", "vector"))
        or (not isinstance(mode, str) and ml_int(mode) == 0)
    )
    vec_pivot = mode is not None and (
        (isinstance(mode, str) and mode.lower() == "vector")
        or (not isinstance(mode, str) and ml_int(mode) == 0)
    )
    if nargout() >= 3:
        q, r, piv = sp_linalg.qr(aa, mode="economic" if econ else "full", pivoting=True)
        if vec_pivot:
            e_out: NDArray[Any] = (piv + 1).astype(np.float64).reshape((1, -1))
        else:
            n_cols = aa.shape[1]
            e_out = np.zeros((n_cols, n_cols), dtype=np.float64)
            e_out[piv, np.arange(n_cols)] = 1.0
        return ml_return(ml_array(q), ml_array(r), e_out)
    q, r = sp_linalg.qr(aa, mode="economic" if econ else "full")
    if nargout() <= 1:
        return ml_array(r)
    return ml_return(ml_array(q), ml_array(r))


def svd(a: Any, mode: Any = None) -> Any:
    """MATLAB ``svd(A)`` / ``svd(A, 0)`` mapped to ``scipy.linalg.svd``."""
    aa = ml_array(a)
    econ = mode is not None and (
        (isinstance(mode, str) and mode.lower() == "econ")
        or (not isinstance(mode, str) and ml_int(mode) == 0)
    )
    u, s, vh = sp_linalg.svd(aa, full_matrices=not econ)
    if nargout() <= 1:
        return s.reshape((-1, 1))
    s_mat = np.zeros((u.shape[1], vh.shape[0]), dtype=s.dtype)
    np.fill_diagonal(s_mat, s)
    return ml_return(ml_array(u), s_mat, ml_array(vh.conj().T))


def norm(x: Any, p: Any = 2) -> NDArray[np.float64]:
    """MATLAB ``norm(X, p)``."""
    if isinstance(x, MatlabObject) and hasattr(x, "norm"):
        return ml_array(x.norm(p))
    a = ml_array(x)
    if a.size == 0:
        return ml_array(0.0)
    if isinstance(p, str):
        if p.lower() == "fro":
            return ml_array(float(np.linalg.norm(a, "fro")))
        msg = f"Unsupported norm string {p!r}"
        raise ValueError(msg)
    p_val = ml_scalar(p)
    # Vector norm when either dimension is 1
    if a.shape[0] == 1 or a.shape[1] == 1:
        v = a.ravel(order="F")
        return ml_array(float(np.linalg.norm(v, ord=p_val)))
    return ml_array(float(np.linalg.norm(a, ord=p_val)))


def kron(a: Any, b: Any) -> NDArray[Any]:
    return ml_array(np.kron(ml_array(a), ml_array(b)))


def bsxfun(func: Callable[[Any, Any], Any], a: Any, b: Any) -> Any:
    return func(ml_array(a), ml_array(b))


# =========================================================================
# Shape, Creation & Manipulation Builtins
# =========================================================================


def size(x: Any, dim: Any = None) -> Any:
    if isinstance(x, MatlabObject) and hasattr(x, "size"):
        return x.size(dim) if dim is not None else x.size()
    if isinstance(x, list):
        if not x:
            shape: tuple[int, ...] = (0, 0)
        elif isinstance(x[0], list):
            shape = (len(x), len(x[0]))
        else:
            shape = (1, len(x))
        if dim is not None:
            d = ml_int(dim) - 1
            return ml_array(float(shape[d] if d < len(shape) else 1))
        req = nargout()
        if req <= 1:
            return np.array([list(map(float, shape))], dtype=np.float64)
        return tuple(ml_array(float(shape[i] if i < len(shape) else 1)) for i in range(req))
    if isinstance(x, str):
        shape = (1, len(x))
        if dim is not None:
            d = ml_int(dim) - 1
            return ml_array(float(shape[d] if d < len(shape) else 1))
        req = nargout()
        if req <= 1:
            return np.array([list(map(float, shape))], dtype=np.float64)
        return tuple(ml_array(float(shape[i] if i < len(shape) else 1)) for i in range(req))
    a = ml_array(x)
    if dim is not None:
        d = ml_int(dim) - 1
        val = a.shape[d] if d < a.ndim else 1
        return ml_array(float(val))
    req = nargout()
    if req <= 1:
        return np.array([list(map(float, a.shape))], dtype=np.float64)
    dims = [ml_array(float(a.shape[i] if i < a.ndim else 1)) for i in range(req)]
    return tuple(dims)


def length(x: Any) -> NDArray[np.float64]:
    if isinstance(x, MatlabObject) and hasattr(x, "length"):
        return ml_array(x.length())
    if isinstance(x, list):
        if not x:
            return ml_array(0.0)
        if isinstance(x[0], list):
            return ml_array(float(_py_builtins.max(len(x), len(x[0]))))
        return ml_array(float(len(x)))
    if isinstance(x, str):
        return ml_array(float(len(x)))
    a = ml_array(x)
    if a.size == 0:
        return ml_array(0.0)
    return ml_array(float(_py_builtins.max(a.shape)))


def numel(x: Any) -> NDArray[np.float64]:
    if isinstance(x, list):
        if not x:
            return ml_array(0.0)
        if isinstance(x[0], list):
            return ml_array(float(len(x) * len(x[0])))
        return ml_array(float(len(x)))
    if isinstance(x, str):
        return ml_array(float(len(x)))
    if isinstance(x, MatlabObject):
        return ml_array(1.0)
    a = ml_array(x)
    return ml_array(float(a.size))


def ndims(x: Any) -> NDArray[np.float64]:
    a = ml_array(x)
    return ml_array(float(_py_builtins.max(a.ndim, 2)))


def _parse_shape_args(args: tuple[Any, ...]) -> tuple[int, ...]:
    filtered: list[Any] = []
    i = 0
    while i < len(args):
        arg = args[i]
        if isinstance(arg, str):
            if arg.lower() == "like":
                i += 2
                continue
            i += 1
            continue
        filtered.append(arg)
        i += 1
    if not filtered:
        return (1, 1)
    if len(filtered) == 1:
        a = ml_array(filtered[0])
        if a.size == 1:
            n = ml_int(a)
            return (n, n)
        return tuple(ml_int(v) for v in a.ravel(order="F"))
    return tuple(ml_int(arg) for arg in filtered)


def zeros(*args: Any) -> NDArray[np.float64]:
    return np.zeros(_parse_shape_args(args), dtype=np.float64)


def ones(*args: Any) -> NDArray[np.float64]:
    return np.ones(_parse_shape_args(args), dtype=np.float64)


def eye(*args: Any) -> NDArray[np.float64]:
    shape = _parse_shape_args(args)
    return np.eye(shape[0], shape[1], dtype=np.float64)


def repmat(a: Any, *reps: Any) -> NDArray[Any]:
    arr = ml_array(a)
    shape = _parse_shape_args(reps)
    return np.tile(arr, shape)


def reshape(a: Any, *dims: Any) -> NDArray[Any]:
    arr = ml_array(a)
    parsed: list[int] = []
    for d in dims:
        da = ml_array(d)
        if da.size == 0:
            parsed.append(-1)
        else:
            parsed.extend(ml_int(v) for v in da.ravel(order="F"))
    return arr.reshape(tuple(parsed), order="F")


def flipud(x: Any) -> Any:
    if isinstance(x, MatlabObject) and hasattr(x, "flipud"):
        return x.flipud()
    return np.flip(ml_array(x), axis=0).copy()


def fliplr(x: Any) -> Any:
    if isinstance(x, MatlabObject) and hasattr(x, "fliplr"):
        return x.fliplr()
    return np.flip(ml_array(x), axis=1).copy()


def flip(x: Any, dim: Any = None) -> NDArray[Any]:
    a = ml_array(x)
    axis = ml_int(dim) - 1 if dim is not None else _first_nonsingleton_axis(a)
    return np.flip(a, axis=axis).copy()


def find(x: Any, k: Any = None, direction: str = "first") -> Any:
    a = ml_array(x)
    flat_nz = np.flatnonzero(a.ravel(order="F") != 0)
    if k is not None:
        k_int = ml_int(k)
        flat_nz = flat_nz[:k_int] if direction == "first" else flat_nz[-k_int:]
    if nargout() <= 1:
        idx = (flat_nz + 1).astype(np.float64)
        if a.shape[0] == 1 and a.shape[1] > 1:
            return idx.reshape((1, idx.size))
        return idx.reshape((idx.size, 1))
    rows, cols = np.unravel_index(flat_nz, a.shape, order="F")
    r_arr = (rows + 1).astype(np.float64).reshape((-1, 1))
    c_arr = (cols + 1).astype(np.float64).reshape((-1, 1))
    if nargout() == 2:
        return (r_arr, c_arr)
    v_arr = a.ravel(order="F")[flat_nz].reshape((-1, 1))
    return (r_arr, c_arr, v_arr)


def sort(x: Any, *args: Any) -> Any:
    a = ml_array(x)
    axis = _first_nonsingleton_axis(a)
    descending = False
    for arg in args:
        if isinstance(arg, str):
            descending = arg.lower() == "descend"
        else:
            axis = ml_int(arg) - 1
    order = np.argsort(a, axis=axis, kind="mergesort")
    if descending:
        order = np.flip(order, axis=axis)
    sorted_vals = np.take_along_axis(a, order, axis=axis)
    if nargout() <= 1:
        return sorted_vals
    return (sorted_vals, (order + 1).astype(np.float64))


def linspace(x1: Any, x2: Any, n: Any = 100) -> NDArray[np.float64]:
    return np.linspace(float(ml_scalar(x1)), float(ml_scalar(x2)), ml_int(n)).reshape((1, -1))


# =========================================================================
# Reductions & Elementary Math
# =========================================================================


def _reduce_axis(a: NDArray[Any], dim: Any) -> int:
    return ml_int(dim) - 1 if dim is not None else _first_nonsingleton_axis(a)


def sum(x: Any, dim: Any = None) -> Any:
    if isinstance(x, MatlabObject) and hasattr(x, "sum"):
        return x.sum() if dim is None else x.sum(dim)
    a = ml_array(x)
    axis = _reduce_axis(a, dim)
    return ml_array(np.sum(a, axis=axis, keepdims=True))


def prod(x: Any, dim: Any = None) -> NDArray[Any]:
    a = ml_array(x)
    axis = _reduce_axis(a, dim)
    return ml_array(np.prod(a, axis=axis, keepdims=True))


def cumsum(x: Any, dim: Any = None) -> Any:
    if isinstance(x, MatlabObject) and hasattr(x, "cumsum"):
        return x.cumsum() if dim is None else x.cumsum(dim)
    a = ml_array(x)
    axis = _reduce_axis(a, dim)
    return np.asarray(np.cumsum(a, axis=axis))


def diff(x: Any, n: Any = 1, dim: Any = None) -> Any:
    if isinstance(x, MatlabObject) and hasattr(x, "diff"):
        if dim is not None:
            return x.diff(n, dim)
        return x.diff(n)
    a = ml_array(x)
    order = ml_int(n) if n is not None and ml_array(n).size > 0 else 1
    axis = _reduce_axis(a, dim)
    return np.asarray(np.diff(a, n=order, axis=axis))


def max(a: Any, b: Any = None, dim: Any = None) -> Any:
    owner = ml_find_method_owner("max", (a, b))
    if owner is not None:
        cls, attr = owner
        if dim is not None:
            return getattr(cls, attr)(a, b, dim)
        if b is not None:
            return getattr(cls, attr)(a, b)
        return getattr(cls, attr)(a)
    aa = ml_array(a)
    if b is not None and ml_array(b).size > 0:
        return np.maximum(aa, ml_array(b))
    axis = _reduce_axis(aa, dim)
    vals = np.max(aa, axis=axis, keepdims=True)
    if nargout() <= 1:
        return ml_array(vals)
    idx = (np.argmax(aa, axis=axis, keepdims=True) + 1).astype(np.float64)
    return (ml_array(vals), ml_array(idx))


def min(a: Any, b: Any = None, dim: Any = None) -> Any:
    owner = ml_find_method_owner("min", (a, b))
    if owner is not None:
        cls, attr = owner
        if dim is not None:
            return getattr(cls, attr)(a, b, dim)
        if b is not None:
            return getattr(cls, attr)(a, b)
        return getattr(cls, attr)(a)
    aa = ml_array(a)
    if b is not None and ml_array(b).size > 0:
        return np.minimum(aa, ml_array(b))
    axis = _reduce_axis(aa, dim)
    vals = np.min(aa, axis=axis, keepdims=True)
    if nargout() <= 1:
        return ml_array(vals)
    idx = (np.argmin(aa, axis=axis, keepdims=True) + 1).astype(np.float64)
    return (ml_array(vals), ml_array(idx))


def any(x: Any, dim: Any = None) -> Any:
    if isinstance(x, MatlabObject) and hasattr(x, "any"):
        return x.any() if dim is None else x.any(dim)
    a = ml_array(x)
    if a.size == 0:
        return np.array([[False]], dtype=np.bool_)
    axis = _reduce_axis(a, dim)
    nonzero = (a != 0) & (~np.isnan(a) if np.issubdtype(a.dtype, np.inexact) else True)
    return np.asarray(np.any(nonzero, axis=axis, keepdims=True), dtype=np.bool_)


def all(x: Any, dim: Any = None) -> Any:
    if isinstance(x, MatlabObject) and hasattr(x, "all"):
        return x.all() if dim is None else x.all(dim)
    a = ml_array(x)
    if a.size == 0:
        return np.array([[True]], dtype=np.bool_)
    axis = _reduce_axis(a, dim)
    return np.asarray(np.all(a != 0, axis=axis, keepdims=True), dtype=np.bool_)


def _unary_math(x: Any, fn: Callable[[Any], Any]) -> Any:
    if isinstance(x, MatlabObject) and hasattr(x, "compose"):
        return x.compose(fn)
    return fn(ml_array(x))


def sin(x: Any) -> Any:
    return _unary_math(x, np.sin)


def cos(x: Any) -> Any:
    return _unary_math(x, np.cos)


def tan(x: Any) -> Any:
    return _unary_math(x, np.tan)


def exp(x: Any) -> Any:
    return _unary_math(x, np.exp)


def log(x: Any) -> Any:
    def _log(arr: Any) -> Any:
        with np.errstate(divide="ignore", invalid="ignore"):
            return np.log(arr)

    return _unary_math(x, _log)


def log10(x: Any) -> Any:
    def _log10(arr: Any) -> Any:
        with np.errstate(divide="ignore", invalid="ignore"):
            return np.log10(arr)

    return _unary_math(x, _log10)


def log2(x: Any) -> Any:
    def _log2(arr: Any) -> Any:
        with np.errstate(divide="ignore", invalid="ignore"):
            return np.log2(arr)

    return _unary_math(x, _log2)


def sqrt(x: Any) -> Any:
    if isinstance(x, MatlabObject) and hasattr(x, "sqrt"):
        return x.sqrt()

    def _ml_sqrt(arr: Any) -> Any:
        if np.iscomplexobj(arr) or np.all(arr >= 0) or np.any(np.isnan(arr)):
            with np.errstate(invalid="ignore"):
                return np.sqrt(arr)
        return np.sqrt(arr.astype(np.complex128))

    return _unary_math(x, _ml_sqrt)


def abs(x: Any) -> Any:
    if isinstance(x, MatlabObject) and hasattr(x, "abs"):
        return x.abs()
    return _unary_math(x, np.abs)


def roots(x: Any, *args: Any) -> Any:
    if isinstance(x, MatlabObject) and hasattr(x, "roots"):
        return x.roots(*args)
    c = ml_array(x).ravel(order="F")
    return ml_array(np.roots(c)).reshape((-1, 1))


def minandmax(x: Any, *args: Any) -> Any:
    if isinstance(x, MatlabObject) and hasattr(x, "minandmax"):
        return x.minandmax(*args)
    a = ml_array(x)
    lo, hi = float(np.min(a)), float(np.max(a))
    return ml_return(np.array([[lo], [hi]], dtype=np.float64), ml_empty())


def chebcoeffs(x: Any, *args: Any) -> Any:
    if isinstance(x, MatlabObject) and hasattr(x, "chebcoeffs"):
        return x.chebcoeffs(*args)
    msg = f"chebcoeffs requires a Chebfun/chebtech object, got {type(x).__name__}"
    raise TypeError(msg)


def mean(x: Any, dim: Any = None) -> Any:
    if isinstance(x, MatlabObject) and hasattr(x, "mean"):
        return x.mean()
    a = ml_array(x)
    axis = _reduce_axis(a, dim)
    return ml_array(np.mean(a, axis=axis, keepdims=True))


def disp(x: Any) -> None:
    print(x)


def real(x: Any) -> Any:
    if isinstance(x, MatlabObject) and hasattr(x, "real"):
        return x.real()
    return np.real(ml_array(x)).copy()


def imag(x: Any) -> Any:
    if isinstance(x, MatlabObject) and hasattr(x, "imag"):
        return x.imag()
    return np.imag(ml_array(x)).copy()


def conj(x: Any) -> Any:
    if isinstance(x, MatlabObject) and hasattr(x, "conj"):
        return x.conj()
    return np.conj(ml_array(x))


def sign(x: Any) -> Any:
    if isinstance(x, MatlabObject) and hasattr(x, "sign"):
        return x.sign()
    return np.sign(ml_array(x))


def floor(x: Any) -> NDArray[Any]:
    return np.floor(ml_array(x))


def ceil(x: Any) -> NDArray[Any]:
    return np.ceil(ml_array(x))


def round(x: Any) -> NDArray[Any]:
    # MATLAB round ties away from zero: sign(x) * floor(abs(x) + 0.5)
    a = ml_array(x)
    return np.sign(a) * np.floor(np.abs(a) + 0.5)


def fix(x: Any) -> NDArray[Any]:
    return np.trunc(ml_array(x))


def mod(x: Any, y: Any) -> NDArray[Any]:
    return np.asarray(np.mod(ml_array(x), ml_array(y)))


def rem(x: Any, y: Any) -> NDArray[Any]:
    return np.asarray(np.fmod(ml_array(x), ml_array(y)))


# =========================================================================
# Predicates, Conversions & Utilities
# =========================================================================


def isempty(x: Any) -> NDArray[np.bool_]:
    if x is None:
        return true
    if isinstance(x, MatlabObject) and hasattr(x, "isempty"):
        return np.array([[bool(x.isempty())]], dtype=np.bool_)
    if isinstance(x, (list, tuple, str)):
        return np.array([[len(x) == 0]], dtype=np.bool_)
    return np.array([[ml_array(x).size == 0]], dtype=np.bool_)


def isnan(x: Any) -> Any:
    if isinstance(x, MatlabObject) and hasattr(x, "isnan"):
        return x.isnan()
    return np.asarray(np.isnan(ml_array(x)), dtype=np.bool_)


def isinf(x: Any) -> Any:
    if isinstance(x, MatlabObject) and hasattr(x, "isinf"):
        return x.isinf()
    return np.asarray(np.isinf(ml_array(x)), dtype=np.bool_)


def isfinite(x: Any) -> Any:
    if isinstance(x, MatlabObject) and hasattr(x, "isfinite"):
        return x.isfinite()
    return np.asarray(np.isfinite(ml_array(x)), dtype=np.bool_)


def isreal(x: Any) -> Any:
    if isinstance(x, MatlabObject) and hasattr(x, "isreal"):
        return x.isreal()
    a = ml_array(x)
    if not np.iscomplexobj(a):
        return true
    return np.array([[bool(np.all(a.imag == 0))]], dtype=np.bool_)


def isnumeric(x: Any) -> NDArray[np.bool_]:
    if isinstance(x, (int, float, complex, np.number)):
        return true
    if isinstance(x, np.ndarray) and (
        np.issubdtype(x.dtype, np.number) or np.issubdtype(x.dtype, np.complexfloating)
    ):
        return true
    return false


def iscell(x: Any) -> NDArray[np.bool_]:
    return np.array([[isinstance(x, list)]], dtype=np.bool_)


def ischar(x: Any) -> NDArray[np.bool_]:
    return np.array([[isinstance(x, str)]], dtype=np.bool_)


def islogical(x: Any) -> NDArray[np.bool_]:
    if isinstance(x, (bool, np.bool_)):
        return true
    if isinstance(x, np.ndarray) and x.dtype == np.bool_:
        return true
    return false


def isstruct(x: Any) -> NDArray[np.bool_]:
    return np.array([[isinstance(x, MatlabStruct)]], dtype=np.bool_)


def isa(x: Any, class_name: str) -> NDArray[np.bool_]:
    cname = str(class_name)
    if cname in ("double", "float", "numeric"):
        return isnumeric(x)
    if cname == "logical":
        return islogical(x)
    if cname == "char":
        return ischar(x)
    if cname == "cell":
        return iscell(x)
    if cname == "struct":
        return isstruct(x)
    if cname == "function_handle":
        is_fh = callable(x) and not isinstance(x, (MatlabObject, MatlabStruct))
        return np.array([[is_fh]], dtype=np.bool_)
    for cls in type(x).__mro__:
        if cls.__name__.lower() == cname.lower():
            return true
    return false


def double(x: Any) -> NDArray[Any]:
    a = ml_array(x)
    if np.iscomplexobj(a):
        return a.astype(np.complex128)
    return a.astype(np.float64)


def logical(x: Any) -> NDArray[np.bool_]:
    return np.asarray(ml_array(x) != 0, dtype=np.bool_)


def struct(*args: Any) -> MatlabStruct:
    fields: dict[str, Any] = {}
    for i in range(0, len(args), 2):
        fields[str(args[i])] = args[i + 1]
    return MatlabStruct(**fields)


def cell(*args: Any) -> list[list[Any]]:
    r, c = _parse_shape_args(args)
    return [[ml_empty() for _ in range(c)] for _ in range(r)]


def feval(fn: Any, *args: Any) -> Any:
    if isinstance(fn, MatlabObject) and hasattr(fn, "feval"):
        return fn.feval(*args)
    return fn(*args)


def compose(*args: Any) -> Any:
    """MATLAB ``compose(f, op, ...)`` dispatching to ``MatlabObject.compose``."""
    return ml_dispatch("compose", *args)


def get(obj: Any, prop: Any) -> Any:
    """MATLAB ``get(obj, prop)`` property lookup."""
    if isinstance(obj, MatlabObject) and hasattr(obj, "get"):
        return obj.get(str(prop))
    return getattr(obj, str(prop))


def warning(msg_id_or_msg: Any = "", *args: Any) -> Any:
    if isinstance(msg_id_or_msg, MatlabStruct):
        return msg_id_or_msg
    first = str(msg_id_or_msg)
    if first.lower() in ("off", "on", "query"):
        target_id = str(args[0]) if args else "all"
        return MatlabStruct(identifier=target_id, state=first.lower())
    if args and ":" in first and "%" not in first:
        fmt = str(args[0])
        msg = sprintf(fmt, *args[1:]) if len(args) > 1 else fmt
    else:
        msg = sprintf(first, *args) if args else first
    warnings.warn(msg, RuntimeWarning, stacklevel=2)
    return None


def error(msg_id_or_msg: Any, *args: Any) -> None:
    first = str(msg_id_or_msg)
    if args and ":" in first and " " not in first and "%" not in first:
        err_id = first
        fmt = str(args[0])
        msg = sprintf(fmt, *args[1:]) if len(args) > 1 else fmt
    else:
        err_id = "MATLAB:error"
        msg = sprintf(first, *args) if args else first
    raise MatlabError(msg, identifier=err_id)


def strcmp(a: Any, b: Any) -> NDArray[np.bool_]:
    if isinstance(a, list) or isinstance(b, list):
        if isinstance(a, list) and not isinstance(b, list):
            rows = a if (a and isinstance(a[0], list)) else [a]
            return np.array([[str(el) == str(b) for el in row] for row in rows], dtype=np.bool_)
        if isinstance(b, list) and not isinstance(a, list):
            rows = b if (b and isinstance(b[0], list)) else [b]
            return np.array([[str(a) == str(el) for el in row] for row in rows], dtype=np.bool_)
        ra = a if (a and isinstance(a[0], list)) else [a]
        rb = b if (b and isinstance(b[0], list)) else [b]
        return np.array(
            [
                [str(ea) == str(eb) for ea, eb in zip(row_a, row_b, strict=True)]
                for row_a, row_b in zip(ra, rb, strict=True)
            ],
            dtype=np.bool_,
        )
    return np.array([[str(a) == str(b)]], dtype=np.bool_)


def strcmpi(a: Any, b: Any) -> NDArray[np.bool_]:
    if isinstance(a, list) or isinstance(b, list):
        if isinstance(a, list) and not isinstance(b, list):
            rows = a if (a and isinstance(a[0], list)) else [a]
            return np.array(
                [[str(el).lower() == str(b).lower() for el in row] for row in rows],
                dtype=np.bool_,
            )
        if isinstance(b, list) and not isinstance(a, list):
            rows = b if (b and isinstance(b[0], list)) else [b]
            return np.array(
                [[str(a).lower() == str(el).lower() for el in row] for row in rows],
                dtype=np.bool_,
            )
        ra = a if (a and isinstance(a[0], list)) else [a]
        rb = b if (b and isinstance(b[0], list)) else [b]
        return np.array(
            [
                [str(ea).lower() == str(eb).lower() for ea, eb in zip(row_a, row_b, strict=True)]
                for row_a, row_b in zip(ra, rb, strict=True)
            ],
            dtype=np.bool_,
        )
    return np.array([[str(a).lower() == str(b).lower()]], dtype=np.bool_)


_MATLAB_ESCAPES: dict[str, str] = {
    "n": "\n",
    "t": "\t",
    "r": "\r",
    "b": "\b",
    "\\": "\\",
}


def _unescape_matlab_fmt(fmt: str) -> str:
    out: list[str] = []
    i = 0
    n = len(fmt)
    while i < n:
        ch = fmt[i]
        if ch == "\\" and i + 1 < n and fmt[i + 1] in _MATLAB_ESCAPES:
            out.append(_MATLAB_ESCAPES[fmt[i + 1]])
            i += 2
        else:
            out.append(ch)
            i += 1
    return "".join(out)


def sprintf(fmt: str, *args: Any) -> str:
    decoded = _unescape_matlab_fmt(fmt)
    py_args = tuple(ml_scalar(a) if isinstance(a, np.ndarray) and a.size == 1 else a for a in args)
    return decoded % py_args if py_args else decoded


def fprintf(fmt: str, *args: Any) -> None:
    print(sprintf(fmt, *args), end="")
