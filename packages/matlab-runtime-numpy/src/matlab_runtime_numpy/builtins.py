"""MATLAB builtin shims mapped to NumPy and SciPy."""

from __future__ import annotations

import builtins as _py_builtins
import inspect
import warnings
from collections.abc import Callable
from typing import Any

import numpy as np
from numpy.typing import NDArray
from scipy import linalg as sp_linalg
from scipy import sparse as sp_sparse

from matlab_runtime_numpy.array import (
    _align_nd,
    _squeeze_trailing_singletons,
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
    if axis >= a.ndim:
        if n_int is None or n_int <= 1:
            return a.copy()
        a = a.reshape(a.shape + (1,) * (axis + 1 - a.ndim))
    return _squeeze_trailing_singletons(np.asarray(np.fft.fft(a, n=n_int, axis=axis)))


def ifft(x: Any, *args: Any) -> NDArray[Any]:
    """MATLAB ``ifft(X[, N, DIM, 'symmetric'|'nonsymmetric'])`` along first non-singleton axis."""
    a = ml_array(x)
    symmetric = False
    num_args: list[Any] = []
    for arg in args:
        if isinstance(arg, str):
            low = arg.lower()
            if low == "symmetric":
                symmetric = True
            elif low == "nonsymmetric":
                symmetric = False
        else:
            num_args.append(arg)
    n = num_args[0] if len(num_args) >= 1 else None
    dim = num_args[1] if len(num_args) >= 2 else None
    axis = (
        ml_int(dim) - 1
        if dim is not None and ml_array(dim).size > 0
        else _first_nonsingleton_axis(a)
    )
    n_int = ml_int(n) if n is not None and ml_array(n).size > 0 else None
    if axis >= a.ndim:
        if n_int is None or n_int <= 1:
            res = a.copy()
        else:
            a = a.reshape(a.shape + (1,) * (axis + 1 - a.ndim))
            res = np.asarray(np.fft.ifft(a, n=n_int, axis=axis))
    else:
        res = np.asarray(np.fft.ifft(a, n=n_int, axis=axis))
    res = _squeeze_trailing_singletons(res)
    if symmetric:
        return res.real.copy()
    if np.iscomplexobj(res) and np.all(res.imag == 0):
        return res.real.copy()
    return res


def fft2(x: Any, m: Any = None, n: Any = None) -> NDArray[Any]:
    """MATLAB ``fft2(X[, M, N])`` 2D discrete Fourier transform along axes 0 and 1."""
    a = ml_array(x)
    s: tuple[int, int] | None = None
    if m is not None or n is not None:
        m_int = ml_int(m) if (m is not None and ml_array(m).size > 0) else int(a.shape[0])
        n_int = ml_int(n) if (n is not None and ml_array(n).size > 0) else int(a.shape[1])
        s = (m_int, n_int)
    return np.asarray(np.fft.fft2(a, s=s, axes=(0, 1)))


def ifft2(x: Any, *args: Any) -> NDArray[Any]:
    """MATLAB ``ifft2(X[, M, N][, 'symmetric'|'nonsymmetric'])`` 2D inverse DFT."""
    a = ml_array(x)
    symmetric = False
    num_args: list[Any] = []
    for arg in args:
        if isinstance(arg, str):
            low = arg.lower()
            if low == "symmetric":
                symmetric = True
            elif low == "nonsymmetric":
                symmetric = False
        else:
            num_args.append(arg)
    s: tuple[int, int] | None = None
    if len(num_args) >= 1:
        m_arg = num_args[0]
        n_arg = num_args[1] if len(num_args) >= 2 else None
        m_int = (
            ml_int(m_arg) if (m_arg is not None and ml_array(m_arg).size > 0) else int(a.shape[0])
        )
        n_int = (
            ml_int(n_arg) if (n_arg is not None and ml_array(n_arg).size > 0) else int(a.shape[1])
        )
        s = (m_int, n_int)
    res = np.asarray(np.fft.ifft2(a, s=s, axes=(0, 1)))
    if symmetric:
        return res.real.copy()
    if np.iscomplexobj(res) and np.all(res.imag == 0):
        return res.real.copy()
    return res


def fftn(x: Any, sz: Any = None) -> NDArray[Any]:
    """MATLAB ``fftn(X[, SZ])`` N-dimensional discrete Fourier transform."""
    a = ml_array(x)
    s: tuple[int, ...] | None = None
    axes: tuple[int, ...] | None = None
    if sz is not None and ml_array(sz).size > 0:
        dims = tuple(ml_int(d) for d in ml_array(sz).ravel(order="F"))
        if len(dims) > a.ndim:
            a = a.reshape(a.shape + (1,) * (len(dims) - a.ndim))
        s = dims
        axes = tuple(range(len(dims)))
    return _squeeze_trailing_singletons(np.asarray(np.fft.fftn(a, s=s, axes=axes)))


def ifftn(x: Any, *args: Any) -> NDArray[Any]:
    """MATLAB ``ifftn(X[, SZ][, 'symmetric'|'nonsymmetric'])`` N-dimensional inverse DFT."""
    a = ml_array(x)
    symmetric = False
    sz_arg: Any = None
    for arg in args:
        if isinstance(arg, str):
            low = arg.lower()
            if low == "symmetric":
                symmetric = True
            elif low == "nonsymmetric":
                symmetric = False
        elif sz_arg is None:
            sz_arg = arg
    s: tuple[int, ...] | None = None
    axes: tuple[int, ...] | None = None
    if sz_arg is not None and ml_array(sz_arg).size > 0:
        dims = tuple(ml_int(d) for d in ml_array(sz_arg).ravel(order="F"))
        if len(dims) > a.ndim:
            a = a.reshape(a.shape + (1,) * (len(dims) - a.ndim))
        s = dims
        axes = tuple(range(len(dims)))
    res = np.asarray(np.fft.ifftn(a, s=s, axes=axes))
    if symmetric:
        return _squeeze_trailing_singletons(res.real.copy())
    if np.iscomplexobj(res) and np.all(res.imag == 0):
        return _squeeze_trailing_singletons(res.real.copy())
    return _squeeze_trailing_singletons(res)


def linsolve(a: Any, b: Any, *args: Any) -> Any:
    """MATLAB ``linsolve(A, B)`` mapped to ``scipy.linalg.solve`` (or object method)."""
    cls = ml_object_class(a)
    if cls is not None and hasattr(cls, "linsolve"):
        return cls.linsolve(a, b, *args)
    aa, bb = ml_array(a), ml_array(b)
    sol = ml_array(sp_linalg.solve(aa, bb))
    if nargout() > 1:
        rcond = float(1.0 / np.linalg.cond(aa))
        return ml_return(sol, ml_array(rcond))
    return sol


def qr(a: Any, *args: Any) -> Any:
    """MATLAB ``qr(A)`` / ``qr(A, 0)`` / ``[Q, R, E] = qr(A, ...)`` via ``scipy.linalg.qr``."""
    cls = ml_object_class(a)
    if cls is not None and hasattr(cls, "qr"):
        return cls.qr(a, *args)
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


def svd(a: Any, *args: Any) -> Any:
    """MATLAB ``svd(A)`` / ``svd(A, 0)`` mapped to ``scipy.linalg.svd`` (or object method)."""
    cls = ml_object_class(a)
    if cls is not None and hasattr(cls, "svd"):
        return cls.svd(a, *args)
    mode = args[0] if args else None
    aa = ml_array(a)
    is_econ_str = isinstance(mode, str) and mode.lower() == "econ"
    is_zero_mode = mode is not None and not isinstance(mode, str) and ml_int(mode) == 0
    # MATLAB: svd(A, 0) uses economy size only when m > n; for m <= n it returns full V (n x n).
    econ = is_econ_str or (is_zero_mode and aa.shape[0] > aa.shape[1])
    u, s, vh = sp_linalg.svd(aa, full_matrices=not econ)
    if nargout() <= 1:
        return s.reshape((-1, 1))
    s_mat = np.zeros((u.shape[1], vh.shape[0]), dtype=s.dtype)
    np.fill_diagonal(s_mat, s)
    return ml_return(ml_array(u), s_mat, ml_array(vh.conj().T))


def norm(x: Any, *args: Any) -> NDArray[np.float64]:
    """MATLAB ``norm(X[, p])``."""
    cls = ml_object_class(x)
    if cls is not None and hasattr(cls, "norm"):
        with nargout_context(1):
            return ml_array(cls.norm(x, *args))
    p: Any = args[0] if args else 2
    a = ml_array(x)
    if a.size == 0:
        return ml_array(0.0)
    while a.ndim > 2 and a.shape[-1] == 1:
        a = a.reshape(a.shape[:-1])
    if isinstance(p, str):
        pl = p.lower()
        if pl == "fro":
            return ml_array(float(np.linalg.norm(a, "fro")))
        if pl == "inf":
            p_val: Any = float(np.inf)
        elif pl == "-inf":
            p_val = float(-np.inf)
        else:
            msg = f"Unsupported norm string {p!r}"
            raise ValueError(msg)
    else:
        p_val = ml_scalar(p)
    # Vector norm when either dimension is 1
    if a.ndim == 1 or a.shape[0] == 1 or a.shape[1] == 1:
        v = a.ravel(order="F")
        return ml_array(float(np.linalg.norm(v, ord=p_val)))
    return ml_array(float(np.linalg.norm(a, ord=p_val)))


def kron(a: Any, b: Any, *extra: Any) -> Any:
    owner = ml_find_method_owner("kron", (a, b, *extra))
    if owner is not None:
        cls, attr = owner
        return getattr(cls, attr)(a, b, *extra)
    if sp_sparse.issparse(a) or sp_sparse.issparse(b):
        sa = a if sp_sparse.issparse(a) else ml_array(a)
        sb = b if sp_sparse.issparse(b) else ml_array(b)
        return sp_sparse.kron(sa, sb, format="csc")
    return ml_array(np.kron(ml_array(a), ml_array(b)))


def pagetranspose(x: Any) -> NDArray[Any]:
    """MATLAB ``pagetranspose(X)`` transposing axes 0 and 1 of each 2D page."""
    a = ml_array(x)
    return _squeeze_trailing_singletons(np.swapaxes(a, 0, 1))


def pagectranspose(x: Any) -> NDArray[Any]:
    """MATLAB ``pagectranspose(X)`` conjugate-transposing axes 0 and 1 of each 2D page."""
    a = ml_array(x)
    return _squeeze_trailing_singletons(np.conj(np.swapaxes(a, 0, 1)))


def pagemtimes(*args: Any) -> NDArray[Any]:
    """MATLAB ``pagemtimes(X[, transX], Y[, transY])`` batched 2D page matrix multiply."""
    if len(args) == 2:
        x_raw, y_raw = args
        tx, ty = "none", "none"
    elif len(args) == 3:
        if isinstance(args[1], str):
            x_raw, tx, y_raw = args
            ty = "none"
        else:
            x_raw, y_raw, ty = args
            tx = "none"
    elif len(args) == 4:
        x_raw, tx, y_raw, ty = args
    else:
        raise MatlabError("MATLAB:pagemtimes:nargin", "pagemtimes expects 2 to 4 arguments.")

    x = ml_array(x_raw)
    y = ml_array(y_raw)
    tx_l = str(tx).lower()
    ty_l = str(ty).lower()
    if tx_l == "transpose":
        x = np.swapaxes(x, 0, 1)
    elif tx_l == "ctranspose":
        x = np.conj(np.swapaxes(x, 0, 1))
    if ty_l == "transpose":
        y = np.swapaxes(y, 0, 1)
    elif ty_l == "ctranspose":
        y = np.conj(np.swapaxes(y, 0, 1))

    max_nd = _py_builtins.max(x.ndim, y.ndim, 2)
    if x.ndim < max_nd:
        x = x.reshape(x.shape + (1,) * (max_nd - x.ndim))
    if y.ndim < max_nd:
        y = y.reshape(y.shape + (1,) * (max_nd - y.ndim))

    # Scalar-page special cases
    if (x.shape[0] == 1 and x.shape[1] == 1) or (y.shape[0] == 1 and y.shape[1] == 1):
        return _squeeze_trailing_singletons(np.asarray(x * y))

    # Move page dims to front and matrix dims (0, 1) to (-2, -1) for np.matmul
    x_m = np.moveaxis(x, (0, 1), (-2, -1))
    y_m = np.moveaxis(y, (0, 1), (-2, -1))
    z_m = np.matmul(x_m, y_m)
    z = np.moveaxis(z_m, (-2, -1), (0, 1))
    return _squeeze_trailing_singletons(np.asarray(z))


def bsxfun(func: Callable[[Any, Any], Any], a: Any, b: Any) -> Any:
    from matlab_runtime_numpy.array import (
        ml_ldivide,
        ml_mldivide,
        ml_mpower,
        ml_mrdivide,
        ml_mtimes,
        ml_power,
        ml_rdivide,
        ml_times,
    )

    aa, bb = _align_nd(ml_array(a), ml_array(b))
    # MATLAB bsxfun applies scalar element-wise ops; matrix-op handles act element-wise.
    if func is ml_mtimes:
        return ml_times(aa, bb)
    if func is ml_mrdivide:
        return ml_rdivide(aa, bb)
    if func is ml_mldivide:
        return ml_ldivide(aa, bb)
    if func is ml_mpower:
        return ml_power(aa, bb)
    try:
        return func(aa, bb)
    except (ValueError, TypeError):
        ba, bb_b = np.broadcast_arrays(aa, bb)
        if aa.ndim == 2 and bb.ndim == 2 and (aa.shape[0] == 1 or bb.shape[0] == 1):
            try:
                cols = []
                for j in range(ba.shape[1]):
                    aj = aa[:, j : j + 1] if aa.shape[1] > 1 else aa
                    bj = bb[:, j : j + 1] if bb.shape[1] > 1 else bb
                    cols.append(ml_array(func(aj, bj)))
                return np.concatenate(cols, axis=1)
            except (ValueError, TypeError):
                pass
        out = np.empty(ba.shape, dtype=np.result_type(ba.dtype, bb_b.dtype))
        with np.nditer(
            [ba, bb_b, out],
            flags=["refs_ok"],
            op_flags=[["readonly"], ["readonly"], ["writeonly"]],
        ) as it:
            for x_el, y_el, z_el in it:
                z_el[...] = ml_scalar(func(ml_array(x_el.item()), ml_array(y_el.item())))
        return out


# =========================================================================
# Shape, Creation & Manipulation Builtins
# =========================================================================


def size(x: Any, dim: Any = None) -> Any:
    cls = ml_object_class(x)
    if cls is not None and hasattr(cls, "size"):
        fn = cls.size
        return fn(x, dim) if dim is not None else fn(x)
    if isinstance(x, list):
        if not x or (len(x) == 1 and isinstance(x[0], list) and len(x[0]) == 0):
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
        dim_arr = ml_array(dim)
        if dim_arr.size > 1:
            vals = [
                float(a.shape[ml_int(v) - 1] if (ml_int(v) - 1) < a.ndim else 1)
                for v in dim_arr.ravel(order="F")
            ]
            return np.array([vals], dtype=np.float64)
        d = ml_int(dim) - 1
        val = a.shape[d] if d < a.ndim else 1
        return ml_array(float(val))
    req = nargout()
    if req <= 1:
        return np.array([list(map(float, a.shape))], dtype=np.float64)
    if req < a.ndim:
        tail = 1
        for s_rem in a.shape[req - 1 :]:
            tail *= s_rem
        dims = [ml_array(float(a.shape[i])) for i in range(req - 1)] + [ml_array(float(tail))]
        return tuple(dims)
    dims = [ml_array(float(a.shape[i] if i < a.ndim else 1)) for i in range(req)]
    return tuple(dims)


def length(x: Any) -> Any:
    cls = ml_object_class(x)
    if cls is not None and hasattr(cls, "length"):
        return cls.length(x)
    if isinstance(x, list):
        if not x or (len(x) == 1 and isinstance(x[0], list) and len(x[0]) == 0):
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
            n = _py_builtins.max(0, ml_int(a))
            return (n, n)
        shape_list = [_py_builtins.max(0, ml_int(v)) for v in a.ravel(order="F")]
    else:
        shape_list = [_py_builtins.max(0, ml_int(arg)) for arg in filtered]
    while len(shape_list) > 2 and shape_list[-1] == 1:
        shape_list.pop()
    return tuple(shape_list)


def zeros(*args: Any) -> Any:
    if args:
        cls = ml_object_class(args[0])
        if cls is not None and hasattr(cls, "zeros"):
            return cls.zeros(*args)
    return np.zeros(_parse_shape_args(args), dtype=np.float64)


def ones(*args: Any) -> Any:
    if args:
        cls = ml_object_class(args[0])
        if cls is not None and hasattr(cls, "ones"):
            return cls.ones(*args)
    return np.ones(_parse_shape_args(args), dtype=np.float64)


def eye(*args: Any) -> Any:
    if args:
        cls = ml_object_class(args[0])
        if cls is not None and hasattr(cls, "eye"):
            return cls.eye(*args)
    shape = _parse_shape_args(args)
    return np.eye(shape[0], shape[1], dtype=np.float64)


def repmat(a: Any, *reps: Any) -> Any:
    cls = ml_object_class(a)
    if cls is not None and hasattr(cls, "repmat"):
        return cls.repmat(a, *reps)
    if isinstance(a, list):
        rows_2d = a if (a and isinstance(a[0], list)) else ([a] if a else [])
        shape = _parse_shape_args(reps)
        mr = shape[0] if len(shape) >= 1 else 1
        mc = shape[1] if len(shape) >= 2 else 1
        if not rows_2d or mr == 0 or mc == 0:
            return []
        return [list(row) * mc for _ in range(mr) for row in rows_2d]
    arr = ml_array(a)
    shape = _parse_shape_args(reps)
    nd = _py_builtins.max(arr.ndim, len(shape))
    if arr.ndim < nd:
        arr = arr.reshape(arr.shape + (1,) * (nd - arr.ndim))
    if len(shape) < nd:
        shape = shape + (1,) * (nd - len(shape))
    return _squeeze_trailing_singletons(np.tile(arr, shape))


def reshape(a: Any, *dims: Any) -> Any:
    if isinstance(a, list):
        rows = a if (a and isinstance(a[0], list)) else ([a] if a else [])
        flat = [rows[r][c] for c in range(len(rows[0])) for r in range(len(rows))] if rows else []
        parsed_c: list[int] = []
        for d in dims:
            da = ml_array(d)
            if da.size == 0:
                parsed_c.append(-1)
            elif da.size > 1 and len(dims) == 1:
                parsed_c.extend(ml_int(v) for v in da.ravel(order="F"))
            else:
                parsed_c.append(ml_int(da))
        if len(parsed_c) == 1:
            parsed_c = [parsed_c[0], 1]
        r_dim, c_dim = parsed_c[0], parsed_c[1]
        total = len(flat)
        if r_dim < 0:
            r_dim = total // max(1, c_dim)
        elif c_dim < 0:
            c_dim = total // max(1, r_dim)
        if r_dim == 0 or c_dim == 0:
            return []
        return [[flat[c * r_dim + r] for c in range(c_dim)] for r in range(r_dim)]
    arr = ml_array(a)
    parsed: list[int] = []
    for d in dims:
        da = ml_array(d)
        if da.size == 0:
            parsed.append(-1)
        else:
            parsed.extend(ml_int(v) for v in da.ravel(order="F"))
    return _squeeze_trailing_singletons(arr.reshape(tuple(parsed), order="F"))


def flipud(x: Any) -> Any:
    cls = ml_object_class(x)
    if cls is not None and hasattr(cls, "flipud"):
        return cls.flipud(x)
    if callable(x) and not isinstance(x, np.ndarray):
        return x
    if isinstance(x, list):
        if not x:
            return []
        rows = x if isinstance(x[0], list) else [x]
        return [list(r) for r in reversed(rows)]
    return np.flip(ml_array(x), axis=0).copy()


def fliplr(x: Any) -> Any:
    cls = ml_object_class(x)
    if cls is not None and hasattr(cls, "fliplr"):
        return cls.fliplr(x)
    if callable(x) and not isinstance(x, np.ndarray):
        return x
    if isinstance(x, list):
        if not x:
            return []
        rows = x if isinstance(x[0], list) else [x]
        return [list(reversed(r)) for r in rows]
    return np.flip(ml_array(x), axis=1).copy()


def flip(x: Any, dim: Any = None) -> Any:
    cls = ml_object_class(x)
    if cls is not None and hasattr(cls, "flip"):
        return cls.flip(x) if dim is None else cls.flip(x, dim)
    if callable(x) and not isinstance(x, np.ndarray):
        return x
    if isinstance(x, list):
        if not x:
            return []
        rows = x if isinstance(x[0], list) else [x]
        d = ml_int(dim) if dim is not None else (1 if len(rows) > 1 else 2)
        return flipud(rows) if d == 1 else fliplr(rows)
    a = ml_array(x)
    axis = ml_int(dim) - 1 if dim is not None else _first_nonsingleton_axis(a)
    if axis >= a.ndim:
        return a.copy()
    return np.flip(a, axis=axis).copy()


def find(x: Any, *args: Any) -> Any:
    cls = ml_object_class(x)
    if cls is not None and hasattr(cls, "find"):
        return cls.find(x, *args)
    k = args[0] if len(args) >= 1 else None
    direction = str(args[1]) if len(args) >= 2 else "first"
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


def _reduce_axes(a: NDArray[Any], dim: Any) -> tuple[int, ...]:
    """Parse MATLAB ``dim`` / ``vecdim`` / ``'all'`` into 0-based unique axis tuple."""
    if dim is None:
        return (_first_nonsingleton_axis(a),)
    if isinstance(dim, str) and dim.lower() == "all":
        return tuple(range(a.ndim))
    da = ml_array(dim)
    if da.size == 1:
        return (ml_int(da) - 1,)
    seen: list[int] = []
    for v in da.ravel(order="F"):
        ax = ml_int(v) - 1
        if ax not in seen:
            seen.append(ax)
    return tuple(seen)


def sum(x: Any, *args: Any) -> Any:
    cls = ml_object_class(x)
    if cls is not None and hasattr(cls, "sum"):
        return cls.sum(x, *args)
    dim = None
    for arg in args:
        if isinstance(arg, str) and arg.lower() == "all":
            dim = "all"
        elif not isinstance(arg, str):
            dim = arg
    a = ml_array(x)
    axes = tuple(ax for ax in _reduce_axes(a, dim) if ax < a.ndim)
    if not axes:
        return a.copy()
    return ml_array(np.sum(a, axis=axes, keepdims=True))


def prod(x: Any, *args: Any) -> Any:
    cls = ml_object_class(x)
    if cls is not None and hasattr(cls, "prod"):
        return cls.prod(x, *args)
    dim = None
    for arg in args:
        if isinstance(arg, str) and arg.lower() == "all":
            dim = "all"
        elif not isinstance(arg, str):
            dim = arg
    a = ml_array(x)
    axes = tuple(ax for ax in _reduce_axes(a, dim) if ax < a.ndim)
    if not axes:
        return a.copy()
    return ml_array(np.prod(a, axis=axes, keepdims=True))


def cumsum(x: Any, *args: Any) -> Any:
    cls = ml_object_class(x)
    if cls is not None and hasattr(cls, "cumsum"):
        return cls.cumsum(x, *args)
    dim = args[0] if args else None
    a = ml_array(x)
    axis = _reduce_axis(a, dim)
    if axis >= a.ndim:
        return a.copy()
    return np.asarray(np.cumsum(a, axis=axis))


def diff(x: Any, *args: Any) -> Any:
    cls = ml_object_class(x)
    if cls is not None and hasattr(cls, "diff"):
        return cls.diff(x, *args)
    n = args[0] if len(args) >= 1 else 1
    dim = args[1] if len(args) >= 2 else None
    a = ml_array(x)
    order = ml_int(n) if n is not None and ml_array(n).size > 0 else 1
    axis = _reduce_axis(a, dim)
    if axis >= a.ndim:
        return ml_empty()
    return np.asarray(np.diff(a, n=order, axis=axis))


def _nan_reduce_extremum(
    aa: NDArray[Any], axis: int, *, is_max: bool
) -> tuple[NDArray[Any], NDArray[np.float64]]:
    """MATLAB ``max`` / ``min`` reduction ignoring NaNs by default (``'omitnan'``)."""
    if aa.size == 0:
        out_shape = list(aa.shape)
        out_shape[axis] = 0
        empty = np.empty(tuple(out_shape), dtype=aa.dtype)
        return empty, np.empty(tuple(out_shape), dtype=np.float64)
    if np.iscomplexobj(aa):
        # MATLAB orders complex numbers by magnitude, breaking ties by phase angle
        mag = np.abs(aa)
        if is_max:
            idx_raw = np.argmax(mag, axis=axis, keepdims=True)
        else:
            idx_raw = np.argmin(mag, axis=axis, keepdims=True)
        vals = np.take_along_axis(aa, idx_raw, axis=axis)
        return vals, (idx_raw + 1).astype(np.float64)
    has_nan = np.issubdtype(aa.dtype, np.floating) and bool(np.any(np.isnan(aa)))
    if not has_nan:
        idx_raw = (
            np.argmax(aa, axis=axis, keepdims=True)
            if is_max
            else np.argmin(aa, axis=axis, keepdims=True)
        )
        vals = np.take_along_axis(aa, idx_raw, axis=axis)
        return vals, (idx_raw + 1).astype(np.float64)
    all_nan = np.all(np.isnan(aa), axis=axis, keepdims=True)
    fill = -np.inf if is_max else np.inf
    safe = np.where(np.isnan(aa), fill, aa)
    idx_raw = (
        np.argmax(safe, axis=axis, keepdims=True)
        if is_max
        else np.argmin(safe, axis=axis, keepdims=True)
    )
    vals = np.take_along_axis(aa, idx_raw, axis=axis)
    vals = np.where(all_nan, np.nan, vals)
    return vals, (idx_raw + 1).astype(np.float64)


def _nan_reduce_extremum_axes(
    aa: NDArray[Any], axes: tuple[int, ...], *, is_max: bool
) -> NDArray[Any]:
    """MATLAB ``max`` / ``min`` reduction over multiple axes (``vecdim`` / ``'all'``)."""
    if aa.size == 0:
        out_shape = list(aa.shape)
        for ax in axes:
            out_shape[ax] = 0
        return np.empty(tuple(out_shape), dtype=aa.dtype)
    if np.iscomplexobj(aa):
        out = aa
        for ax in sorted(axes):
            out, _ = _nan_reduce_extremum(out, ax, is_max=is_max)
        return out
    has_nan = np.issubdtype(aa.dtype, np.floating) and bool(np.any(np.isnan(aa)))
    if not has_nan:
        res = (
            np.max(aa, axis=axes, keepdims=True)
            if is_max
            else np.min(aa, axis=axes, keepdims=True)
        )
        return np.asarray(res)
    all_nan = np.all(np.isnan(aa), axis=axes, keepdims=True)
    fill = -np.inf if is_max else np.inf
    safe = np.where(np.isnan(aa), fill, aa)
    vals = np.asarray(
        np.max(safe, axis=axes, keepdims=True)
        if is_max
        else np.min(safe, axis=axes, keepdims=True)
    )
    return np.where(all_nan, np.nan, vals)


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
    if isinstance(b, str) and b.lower() == "all":
        dim = "all"
        b = None
    if b is not None and ml_array(b).size > 0:
        aa_a, bb_a = _align_nd(aa, ml_array(b))
        if np.iscomplexobj(aa_a) or np.iscomplexobj(bb_a):
            return np.where(np.abs(aa_a) >= np.abs(bb_a), aa_a, bb_a)
        return np.fmax(aa_a, bb_a)
    axes = tuple(ax for ax in _reduce_axes(aa, dim) if ax < aa.ndim)
    if not axes:
        if nargout() <= 1:
            return aa.copy()
        return (aa.copy(), np.ones(aa.shape, dtype=np.float64))
    if len(axes) == 1:
        vals, idx = _nan_reduce_extremum(aa, axes[0], is_max=True)
        if nargout() <= 1:
            return ml_array(vals)
        return (ml_array(vals), ml_array(idx))
    vals = _nan_reduce_extremum_axes(aa, axes, is_max=True)
    if nargout() <= 1:
        return ml_array(vals)
    flat = aa.ravel(order="F")
    idx_all = float(np.nanargmax(np.abs(flat) if np.iscomplexobj(flat) else flat) + 1)
    return (ml_array(vals), ml_array(idx_all))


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
    if isinstance(b, str) and b.lower() == "all":
        dim = "all"
        b = None
    if b is not None and ml_array(b).size > 0:
        aa_a, bb_a = _align_nd(aa, ml_array(b))
        if np.iscomplexobj(aa_a) or np.iscomplexobj(bb_a):
            return np.where(np.abs(aa_a) <= np.abs(bb_a), aa_a, bb_a)
        return np.fmin(aa_a, bb_a)
    axes = tuple(ax for ax in _reduce_axes(aa, dim) if ax < aa.ndim)
    if not axes:
        if nargout() <= 1:
            return aa.copy()
        return (aa.copy(), np.ones(aa.shape, dtype=np.float64))
    if len(axes) == 1:
        vals, idx = _nan_reduce_extremum(aa, axes[0], is_max=False)
        if nargout() <= 1:
            return ml_array(vals)
        return (ml_array(vals), ml_array(idx))
    vals = _nan_reduce_extremum_axes(aa, axes, is_max=False)
    if nargout() <= 1:
        return ml_array(vals)
    flat = aa.ravel(order="F")
    idx_all = float(np.nanargmin(np.abs(flat) if np.iscomplexobj(flat) else flat) + 1)
    return (ml_array(vals), ml_array(idx_all))


def any(x: Any, dim: Any = None) -> Any:
    cls = ml_object_class(x)
    if cls is not None and hasattr(cls, "any"):
        fn = cls.any
        return fn(x) if dim is None else fn(x, dim)
    a = ml_array(x)
    if a.size == 0:
        return np.array([[False]], dtype=np.bool_)
    axes = tuple(ax for ax in _reduce_axes(a, dim) if ax < a.ndim)
    nonzero = (a != 0) & (~np.isnan(a) if np.issubdtype(a.dtype, np.inexact) else True)
    if not axes:
        return np.asarray(nonzero, dtype=np.bool_)
    return _squeeze_trailing_singletons(
        np.asarray(np.any(nonzero, axis=axes, keepdims=True), dtype=np.bool_)
    )


def all(x: Any, dim: Any = None) -> Any:
    cls = ml_object_class(x)
    if cls is not None and hasattr(cls, "all"):
        fn = cls.all
        return fn(x) if dim is None else fn(x, dim)
    a = ml_array(x)
    if a.size == 0:
        return np.array([[True]], dtype=np.bool_)
    axes = tuple(ax for ax in _reduce_axes(a, dim) if ax < a.ndim)
    if not axes:
        return np.asarray(a != 0, dtype=np.bool_)
    return _squeeze_trailing_singletons(
        np.asarray(np.all(a != 0, axis=axes, keepdims=True), dtype=np.bool_)
    )


def _unary_math(x: Any, fn: Callable[[Any], Any], method: str | None = None, *extra: Any) -> Any:
    cls = ml_object_class(x)
    if cls is not None:
        if method is not None and hasattr(cls, method):
            return getattr(cls, method)(x, *extra)
        if hasattr(cls, "compose"):
            return cls.compose(x, fn)
    return fn(ml_array(x))


def sin(x: Any, *extra: Any) -> Any:
    return _unary_math(x, np.sin, "sin", *extra)


def cos(x: Any, *extra: Any) -> Any:
    return _unary_math(x, np.cos, "cos", *extra)


def tan(x: Any, *extra: Any) -> Any:
    return _unary_math(x, np.tan, "tan", *extra)


def exp(x: Any, *extra: Any) -> Any:
    return _unary_math(x, np.exp, "exp", *extra)


def log(x: Any, *extra: Any) -> Any:
    def _log(arr: Any) -> Any:
        with np.errstate(divide="ignore", invalid="ignore"):
            return np.lib.scimath.log(arr)

    return _unary_math(x, _log, "log", *extra)


def log10(x: Any, *extra: Any) -> Any:
    def _log10(arr: Any) -> Any:
        with np.errstate(divide="ignore", invalid="ignore"):
            return np.lib.scimath.log10(arr)

    return _unary_math(x, _log10, "log10", *extra)


def log2(x: Any, *extra: Any) -> Any:
    def _log2(arr: Any) -> Any:
        with np.errstate(divide="ignore", invalid="ignore"):
            return np.lib.scimath.log2(arr)

    return _unary_math(x, _log2, "log2", *extra)


def sqrt(x: Any, *extra: Any) -> Any:
    cls = ml_object_class(x)
    if cls is not None and hasattr(cls, "sqrt"):
        return cls.sqrt(x, *extra)

    def _ml_sqrt(arr: Any) -> Any:
        if np.iscomplexobj(arr) or np.all(arr >= 0) or np.any(np.isnan(arr)):
            with np.errstate(invalid="ignore"):
                return np.sqrt(arr)
        return np.sqrt(arr.astype(np.complex128))

    return _unary_math(x, _ml_sqrt)


def abs(x: Any, *extra: Any) -> Any:
    cls = ml_object_class(x)
    if cls is not None and hasattr(cls, "abs"):
        return cls.abs(x, *extra)
    return _unary_math(x, np.abs)


def roots(x: Any, *args: Any) -> Any:
    cls = ml_object_class(x)
    if cls is not None and hasattr(cls, "roots"):
        return cls.roots(x, *args)
    c = ml_array(x).ravel(order="F")
    return ml_array(np.roots(c)).reshape((-1, 1))


def minandmax(x: Any, *args: Any) -> Any:
    cls = ml_object_class(x)
    if cls is not None and hasattr(cls, "minandmax"):
        return cls.minandmax(x, *args)
    a = ml_array(x)
    lo, hi = float(np.min(a)), float(np.max(a))
    return ml_return(np.array([[lo], [hi]], dtype=np.float64), ml_empty())


def chebcoeffs(x: Any, *args: Any) -> Any:
    cls = ml_object_class(x)
    if cls is not None and hasattr(cls, "chebcoeffs"):
        return cls.chebcoeffs(x, *args)
    msg = f"chebcoeffs requires a Chebfun/chebtech object, got {type(x).__name__}"
    raise TypeError(msg)


def mean(x: Any, dim: Any = None) -> Any:
    cls = ml_object_class(x)
    if cls is not None and hasattr(cls, "mean"):
        fn = cls.mean
        return fn(x) if dim is None else fn(x, dim)
    a = ml_array(x)
    axes = tuple(ax for ax in _reduce_axes(a, dim) if ax < a.ndim)
    if not axes:
        return a.copy()
    return ml_array(np.mean(a, axis=axes, keepdims=True))


def disp(x: Any) -> None:
    print(x)


def real(x: Any, *extra: Any) -> Any:
    cls = ml_object_class(x)
    if cls is not None and hasattr(cls, "real"):
        return cls.real(x, *extra)
    return np.real(ml_array(x)).copy()


def imag(x: Any, *extra: Any) -> Any:
    cls = ml_object_class(x)
    if cls is not None and hasattr(cls, "imag"):
        return cls.imag(x, *extra)
    return np.imag(ml_array(x)).copy()


def conj(x: Any, *extra: Any) -> Any:
    cls = ml_object_class(x)
    if cls is not None and hasattr(cls, "conj"):
        return cls.conj(x, *extra)
    return np.conj(ml_array(x))


def sign(x: Any, *extra: Any) -> Any:
    cls = ml_object_class(x)
    if cls is not None and hasattr(cls, "sign"):
        return cls.sign(x, *extra)
    return np.sign(ml_array(x))


def floor(x: Any, *extra: Any) -> Any:
    cls = ml_object_class(x)
    if cls is not None and hasattr(cls, "floor"):
        return cls.floor(x, *extra)
    a = ml_array(x)
    if np.iscomplexobj(a):
        return np.floor(a.real) + 1j * np.floor(a.imag)
    return np.floor(a)


def ceil(x: Any, *extra: Any) -> Any:
    cls = ml_object_class(x)
    if cls is not None and hasattr(cls, "ceil"):
        return cls.ceil(x, *extra)
    a = ml_array(x)
    if np.iscomplexobj(a):
        return np.ceil(a.real) + 1j * np.ceil(a.imag)
    return np.ceil(a)


def _round_array(a: NDArray[Any], digits: int | None = None) -> NDArray[Any]:
    if digits is not None and digits != 0:
        scale = 10.0**digits
        if np.iscomplexobj(a):
            re = np.sign(a.real) * np.floor(np.abs(a.real) * scale + 0.5) / scale
            im = np.sign(a.imag) * np.floor(np.abs(a.imag) * scale + 0.5) / scale
            return re + 1j * im
        return np.sign(a) * np.floor(np.abs(a) * scale + 0.5) / scale
    # MATLAB round ties away from zero: sign(x) * floor(abs(x) + 0.5)
    if np.iscomplexobj(a):
        re = np.sign(a.real) * np.floor(np.abs(a.real) + 0.5)
        im = np.sign(a.imag) * np.floor(np.abs(a.imag) + 0.5)
        return re + 1j * im
    return np.sign(a) * np.floor(np.abs(a) + 0.5)


def round(x: Any, *extra: Any) -> Any:
    cls = ml_object_class(x)
    if cls is not None and hasattr(cls, "round"):
        return cls.round(x, *extra)
    digits: int | None = ml_int(extra[0]) if extra and not isinstance(extra[0], str) else None
    if sp_sparse.issparse(x):
        out = x.tocsc().copy()
        out.data = _round_array(np.asarray(out.data), digits)
        out.eliminate_zeros()
        return out
    return _round_array(ml_array(x), digits)


def fix(x: Any, *extra: Any) -> Any:
    cls = ml_object_class(x)
    if cls is not None and hasattr(cls, "fix"):
        return cls.fix(x, *extra)
    a = ml_array(x)
    if np.iscomplexobj(a):
        return np.trunc(a.real) + 1j * np.trunc(a.imag)
    return np.trunc(a)


def mod(x: Any, y: Any, *extra: Any) -> Any:
    owner = ml_find_method_owner("mod", (x, y))
    if owner is not None:
        cls, attr = owner
        return getattr(cls, attr)(x, y, *extra)
    return np.asarray(np.mod(ml_array(x), ml_array(y)))


def rem(x: Any, y: Any, *extra: Any) -> Any:
    owner = ml_find_method_owner("rem", (x, y))
    if owner is not None:
        cls, attr = owner
        return getattr(cls, attr)(x, y, *extra)
    return np.asarray(np.fmod(ml_array(x), ml_array(y)))


# =========================================================================
# Predicates, Conversions & Utilities
# =========================================================================


def isempty(x: Any) -> NDArray[np.bool_]:
    if x is None:
        return true
    cls = ml_object_class(x)
    if cls is not None and hasattr(cls, "isempty"):
        with nargout_context(1):
            return np.array([[bool(ml_scalar(cls.isempty(x)))]], dtype=np.bool_)
    if isinstance(x, (list, tuple, str)):
        return np.array([[len(x) == 0]], dtype=np.bool_)
    return np.array([[ml_array(x).size == 0]], dtype=np.bool_)


def isnan(x: Any) -> Any:
    cls = ml_object_class(x)
    if cls is not None and hasattr(cls, "isnan"):
        return cls.isnan(x)
    return np.asarray(np.isnan(ml_array(x)), dtype=np.bool_)


def isinf(x: Any) -> Any:
    cls = ml_object_class(x)
    if cls is not None and hasattr(cls, "isinf"):
        return cls.isinf(x)
    return np.asarray(np.isinf(ml_array(x)), dtype=np.bool_)


def isfinite(x: Any) -> Any:
    cls = ml_object_class(x)
    if cls is not None and hasattr(cls, "isfinite"):
        return cls.isfinite(x)
    return np.asarray(np.isfinite(ml_array(x)), dtype=np.bool_)


def isreal(x: Any) -> Any:
    cls = ml_object_class(x)
    if cls is not None and hasattr(cls, "isreal"):
        return cls.isreal(x)
    if sp_sparse.issparse(x):
        ok = (not np.iscomplexobj(x.data)) or bool(np.all(x.data.imag == 0))
        return np.array([[ok]], dtype=np.bool_)
    a = ml_array(x)
    if not np.iscomplexobj(a):
        return true
    return np.array([[bool(np.all(a.imag == 0))]], dtype=np.bool_)


def isnumeric(x: Any) -> NDArray[np.bool_]:
    if isinstance(x, (int, float, complex, np.number)):
        return true
    if sp_sparse.issparse(x):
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
    target_cls = ml_object_class(x) or type(x)
    for cls in target_cls.__mro__:
        if cls.__name__.lower() == cname.lower():
            return true
    return false


def double(x: Any) -> Any:
    cls = ml_object_class(x)
    if cls is not None and hasattr(cls, "double"):
        return cls.double(x)
    a = ml_array(x)
    if np.iscomplexobj(a):
        return a.astype(np.complex128)
    return a.astype(np.float64)


def logical(x: Any) -> Any:
    cls = ml_object_class(x)
    if cls is not None and hasattr(cls, "logical"):
        return cls.logical(x)
    return np.asarray(ml_array(x) != 0, dtype=np.bool_)


def struct(*args: Any) -> MatlabStruct:
    fields: dict[str, Any] = {}
    for i in range(0, len(args), 2):
        fields[str(args[i])] = args[i + 1]
    return MatlabStruct(**fields)


def cell(*args: Any) -> list[list[Any]]:
    r, c = _parse_shape_args(args)
    return [[ml_empty() for _ in range(c)] for _ in range(r)]


class _MissingMatlabArg:
    """Sentinel for trailing omitted MATLAB anonymous-function arguments.

    MATLAB allows calling ``@(x, y, z) expr`` with fewer arguments as long as
    the omitted trailing parameters are never evaluated.
    """

    def __repr__(self) -> str:
        return "<MissingMatlabArg>"


_MISSING_MATLAB_ARG = _MissingMatlabArg()


def _call_with_matlab_arity(fn: Any, args: tuple[Any, ...] | list[Any]) -> Any:
    """Call *fn* with *args*, padding unused trailing parameters like MATLAB."""
    try:
        return fn(*args)
    except TypeError as exc:
        if "missing" not in str(exc) or "required positional argument" not in str(exc):
            raise
        try:
            sig = inspect.signature(fn)
        except (TypeError, ValueError):
            raise exc from None
        req = _py_builtins.sum(
            1
            for p in sig.parameters.values()
            if p.kind
            in (inspect.Parameter.POSITIONAL_ONLY, inspect.Parameter.POSITIONAL_OR_KEYWORD)
            and p.default is inspect.Parameter.empty
        )
        if len(args) >= req:
            raise
        padded = (*args, *(_MISSING_MATLAB_ARG,) * (req - len(args)))
        return fn(*padded)


def feval(fn: Any, *args: Any) -> Any:
    from matlab_runtime_numpy.array import _fast_chebfun_scalar_feval
    from matlab_runtime_numpy.context import _flatten_csl

    flat_args = _flatten_csl(args)
    if len(flat_args) == 1:
        fast_ok, fast_val = _fast_chebfun_scalar_feval(fn, flat_args[0])
        if fast_ok:
            return fast_val
    cls = ml_object_class(fn)
    if cls is not None and hasattr(cls, "feval"):
        return cls.feval(fn, *flat_args)
    return _call_with_matlab_arity(fn, flat_args)


def compose(*args: Any) -> Any:
    """MATLAB ``compose(f, op, ...)`` dispatching to ``MatlabObject.compose``."""
    return ml_dispatch("compose", *args)


def get(obj: Any, prop: Any, *extra: Any) -> Any:
    """MATLAB ``get(obj, prop[, ...])`` property lookup."""
    cls = ml_object_class(obj)
    if cls is not None and hasattr(cls, "get"):
        return cls.get(obj, str(prop), *extra)
    return getattr(obj, str(prop))


def set(obj: Any, *args: Any) -> Any:
    """MATLAB ``set(obj, prop, val, ...)`` property setter with OOP dispatch."""
    cls = ml_object_class(obj)
    if cls is not None and hasattr(cls, "set"):
        return cls.set(obj, *args)
    if isinstance(obj, (MatlabObject, MatlabStruct)):
        for i in range(0, len(args) - 1, 2):
            setattr(obj, str(args[i]), args[i + 1])
    return obj


_LAST_WARNING: tuple[str, str] = ("", "")


def lastwarn(*args: Any) -> Any:
    """MATLAB ``[msg, id] = lastwarn()`` / ``lastwarn(msg, id)``."""
    global _LAST_WARNING
    prev = _LAST_WARNING
    if len(args) == 1:
        _LAST_WARNING = (str(args[0]), "")
    elif len(args) >= 2:
        _LAST_WARNING = (str(args[0]), str(args[1]))
    if nargout() <= 1:
        return prev[0]
    return ml_return(prev[0], prev[1])


def warning(msg_id_or_msg: Any = "", *args: Any) -> Any:
    global _LAST_WARNING
    if isinstance(msg_id_or_msg, MatlabStruct):
        return msg_id_or_msg
    first = str(msg_id_or_msg)
    if not first and not args:
        return MatlabStruct(identifier="all", state="on")
    if first.lower() in ("off", "on", "query"):
        target_id = str(args[0]) if args else "all"
        return MatlabStruct(identifier=target_id, state=first.lower())
    if args and ":" in first and "%" not in first:
        err_id = first
        fmt = str(args[0])
        msg = sprintf(fmt, *args[1:]) if len(args) > 1 else fmt
    else:
        err_id = ""
        msg = sprintf(first, *args) if args else first
    _LAST_WARNING = (msg, err_id)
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
        if len(ra) == 1 and len(ra[0]) == 1:
            sa = str(ra[0][0])
            return np.array([[sa == str(eb) for eb in row_b] for row_b in rb], dtype=np.bool_)
        if len(rb) == 1 and len(rb[0]) == 1:
            sb = str(rb[0][0])
            return np.array([[str(ea) == sb for ea in row_a] for row_a in ra], dtype=np.bool_)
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
        if len(ra) == 1 and len(ra[0]) == 1:
            sa = str(ra[0][0]).lower()
            return np.array(
                [[sa == str(eb).lower() for eb in row_b] for row_b in rb], dtype=np.bool_
            )
        if len(rb) == 1 and len(rb[0]) == 1:
            sb = str(rb[0][0]).lower()
            return np.array(
                [[str(ea).lower() == sb for ea in row_a] for row_a in ra], dtype=np.bool_
            )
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
    py_args_list: list[Any] = []
    for a in args:
        v: Any = ml_scalar(a) if isinstance(a, np.ndarray) and a.size == 1 else a
        if isinstance(v, (complex, np.complexfloating)):
            v = float(complex(v).real)
        py_args_list.append(v)
    py_args = tuple(py_args_list)
    return decoded % py_args if py_args else decoded


def fprintf(fmt: str, *args: Any) -> None:
    print(sprintf(fmt, *args), end="")
