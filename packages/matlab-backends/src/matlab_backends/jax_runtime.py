"""Pure functional, ``jax.grad``-differentiable MATLAB runtime primitives for JAX."""

from __future__ import annotations

from collections.abc import Callable
from contextlib import contextmanager
from contextvars import ContextVar
from typing import Any, cast

import jax
import jax.numpy as jnp

# Spectral methods require IEEE 754 float64 precision.
jax.config.update("jax_enable_x64", True)  # type: ignore[no-untyped-call]

_JAX_NARGOUT: ContextVar[int] = ContextVar("matlab_jax_nargout", default=1)

ML_COLON: slice = slice(None)

pi: float = float(jnp.pi)
eps: float = float(jnp.finfo(jnp.float64).eps)  # type: ignore[no-untyped-call]
inf: float = float("inf")
Inf: float = float("inf")
nan: float = float("nan")
NaN: float = float("nan")


def nargout() -> int:
    return _JAX_NARGOUT.get()


@contextmanager
def nargout_context(count: int) -> Any:
    token = _JAX_NARGOUT.set(int(count))
    try:
        yield
    finally:
        _JAX_NARGOUT.reset(token)


def jl_call_nargout(count: int, fn: Callable[..., Any], *args: Any, **kwargs: Any) -> Any:
    with nargout_context(count):
        return fn(*args, **kwargs)


def jl_return(*outputs: Any) -> Any:
    if not outputs:
        return None
    req = _JAX_NARGOUT.get()
    if req <= 1:
        return outputs[0]
    return outputs[:req]


def jl_empty() -> jax.Array:
    return jnp.empty((0, 0), dtype=jnp.float64)


def jl_array(x: Any) -> jax.Array:
    """Convert *x* to a 2D-minimum float64/complex128 JAX array without breaking tracers."""
    if x is None:
        return jl_empty()
    if isinstance(x, jax.Array):
        if x.ndim == 0:
            return x.reshape((1, 1))
        if x.ndim == 1:
            return x.reshape((1, x.shape[0]))
        return x
    if isinstance(x, bool):
        return jnp.asarray([[x]], dtype=jnp.bool_)
    if isinstance(x, (int, float)):
        return jnp.asarray([[float(x)]], dtype=jnp.float64)
    if isinstance(x, complex):
        return jnp.asarray([[complex(x)]], dtype=jnp.complex128)
    arr = jnp.asarray(x)
    if arr.ndim == 0:
        return arr.reshape((1, 1))
    if arr.ndim == 1:
        return arr.reshape((1, arr.shape[0]))
    return arr


def jl_int(x: Any) -> int:
    """Extract a static Python ``int`` for array shapes, loop bounds, and slice indices."""
    if isinstance(x, (int, float)):
        return int(round(x))
    arr = jnp.asarray(x)
    return int(round(float(arr.reshape(-1)[0])))


def jl_bool(x: Any) -> bool:
    if isinstance(x, bool):
        return x
    if isinstance(x, (int, float)):
        return bool(x != 0)
    arr = jnp.asarray(x)
    if arr.size == 0:
        return False
    return bool(jnp.all(arr != 0))


def jl_colon(start: Any, stop: Any, step: Any = 1) -> jax.Array:
    s0 = jl_int(start)
    s1 = jl_int(stop)
    dt = jl_int(step)
    if dt == 0 or (dt > 0 and s0 > s1) or (dt < 0 and s0 < s1):
        return jnp.empty((1, 0), dtype=jnp.float64)
    count = (s1 - s0) // dt + 1
    vec = jnp.arange(count, dtype=jnp.float64) * float(dt) + float(s0)
    return vec.reshape((1, count))


def jl_horzcat(*items: Any) -> jax.Array:
    arrays = [jl_array(item) for item in items]
    non_empty = [a for a in arrays if not (a.size == 0 and a.shape == (0, 0))]
    if not non_empty:
        return jl_empty()
    non_zero = [a for a in non_empty if a.size > 0]
    return jnp.concatenate(non_zero if non_zero else non_empty, axis=1)


def jl_vertcat(*items: Any) -> jax.Array:
    arrays = [jl_array(item) for item in items]
    non_empty = [a for a in arrays if not (a.size == 0 and a.shape == (0, 0))]
    if not non_empty:
        return jl_empty()
    non_zero = [a for a in non_empty if a.size > 0]
    return jnp.concatenate(non_zero if non_zero else non_empty, axis=0)


def jl_end(arr: Any, dim: int, total_dims: int) -> int:
    a = jl_array(arr)
    if total_dims <= 1:
        return int(a.size)
    if dim < a.ndim:
        return int(a.shape[dim])
    return 1


def _norm_1d(idx: Any, dim_size: int) -> jax.Array:
    if isinstance(idx, slice) and idx == ML_COLON:
        return jnp.arange(dim_size, dtype=jnp.int32)
    if isinstance(idx, (int, float)):
        return jnp.asarray([jl_int(idx) - 1], dtype=jnp.int32)
    a = jl_array(idx)
    if a.dtype == jnp.bool_:
        return jnp.nonzero(a.reshape(-1), size=None)[0].astype(jnp.int32)
    return (jnp.rint(jnp.real(a.reshape(-1))).astype(jnp.int32) - 1)


def jl_get(arr: Any, *indices: Any) -> jax.Array:
    a = jl_array(arr)
    if len(indices) == 1:
        idx = indices[0]
        if isinstance(idx, slice) and idx == ML_COLON:
            return a.T.reshape((-1, 1))
        flat = a.T.reshape(-1)  # Fortran column-major order
        if isinstance(idx, (int, float)):
            return flat[jl_int(idx) - 1].reshape((1, 1))
        idx_arr = jl_array(idx)
        pos = jnp.rint(jnp.real(idx_arr.T.reshape(-1))).astype(jnp.int32) - 1
        selected = flat[pos]
        if a.shape[1] == 1 and idx_arr.shape[0] == 1:
            return selected.reshape((selected.size, 1))
        return selected.reshape(idx_arr.shape)

    if len(indices) == 2:
        rows = _norm_1d(indices[0], a.shape[0])
        cols = _norm_1d(indices[1], a.shape[1])
        return a[jnp.ix_(rows, cols)]

    msg = f"Unsupported indexing arity {len(indices)} in jl_get"
    raise NotImplementedError(msg)


def jl_set(arr: Any, value: Any, *indices: Any) -> jax.Array:
    """Functional (immutable) 1-based indexed update backed by JAX ``.at[...].set(...)``."""
    a = jl_array(arr)
    v = jl_array(value)
    common = jnp.result_type(a.dtype, v.dtype)
    a = a.astype(common)
    v = v.astype(common)

    if len(indices) == 1:
        idx = indices[0]
        if isinstance(idx, slice) and idx == ML_COLON:
            return jnp.broadcast_to(v, a.shape)
        flat = a.T.reshape(-1)
        if isinstance(idx, (int, float)):
            pos = jl_int(idx) - 1
            if pos >= flat.size:
                pad = jnp.zeros(pos + 1 - flat.size, dtype=flat.dtype)
                flat = jnp.concatenate([flat, pad])
            flat = flat.at[pos].set(v.reshape(-1)[0])
        else:
            pos_arr = _norm_1d(idx, a.size)
            max_pos = int(jnp.max(pos_arr)) if pos_arr.size > 0 else -1
            if max_pos >= flat.size:
                pad = jnp.zeros(max_pos + 1 - flat.size, dtype=flat.dtype)
                flat = jnp.concatenate([flat, pad])
            val_in = v.reshape(-1)[0] if v.size == 1 else v.T.reshape(-1)
            flat = flat.at[pos_arr].set(val_in)
        if a.shape[0] <= 1:
            return flat.reshape((1, flat.size))
        if a.shape[1] <= 1:
            return flat.reshape((flat.size, 1))
        return flat.reshape((a.shape[1], a.shape[0])).T

    if len(indices) == 2:
        rows = _norm_1d(indices[0], a.shape[0])
        cols = _norm_1d(indices[1], a.shape[1])
        val_in = v.reshape(-1)[0] if v.size == 1 else v.reshape((rows.size, cols.size))
        return a.at[jnp.ix_(rows, cols)].set(val_in)

    msg = f"Unsupported indexing arity {len(indices)} in jl_set"
    raise NotImplementedError(msg)


def jl_iter(iterable: Any) -> list[Any]:
    a = jl_array(iterable)
    if a.size == 0:
        return []
    if a.shape[0] == 1:
        return [int(v) if float(v).is_integer() else float(v) for v in a[0].tolist()]
    return [a[:, j : j + 1] for j in range(a.shape[1])]


# Operators
def jl_add(a: Any, b: Any) -> jax.Array:
    return jl_array(a) + jl_array(b)


def jl_sub(a: Any, b: Any) -> jax.Array:
    return jl_array(a) - jl_array(b)


def jl_neg(a: Any) -> jax.Array:
    return -jl_array(a)


def jl_pos(a: Any) -> jax.Array:
    return +jl_array(a)


def jl_times(a: Any, b: Any) -> jax.Array:
    return jl_array(a) * jl_array(b)


def jl_mtimes(a: Any, b: Any) -> jax.Array:
    aa, bb = jl_array(a), jl_array(b)
    if aa.size == 1 or bb.size == 1:
        return aa * bb
    return aa @ bb


def jl_rdivide(a: Any, b: Any) -> jax.Array:
    return jl_array(a) / jl_array(b)


def jl_ldivide(a: Any, b: Any) -> jax.Array:
    return jl_array(b) / jl_array(a)


def jl_mrdivide(a: Any, b: Any) -> jax.Array:
    aa, bb = jl_array(a), jl_array(b)
    if bb.size == 1:
        return aa / bb
    return cast(jax.Array, jnp.linalg.solve(bb.T, aa.T).T)


def jl_mldivide(a: Any, b: Any) -> jax.Array:
    aa, bb = jl_array(a), jl_array(b)
    if aa.size == 1:
        return bb / aa
    return cast(jax.Array, jnp.linalg.solve(aa, bb))


def jl_power(a: Any, b: Any) -> jax.Array:
    return jnp.power(jl_array(a), jl_array(b))


def jl_mpower(a: Any, b: Any) -> jax.Array:
    aa, bb = jl_array(a), jl_array(b)
    if aa.size == 1 and bb.size == 1:
        return jnp.power(aa, bb)
    return cast(jax.Array, jnp.linalg.matrix_power(aa, jl_int(bb)))


def jl_transpose(a: Any) -> jax.Array:
    return jl_array(a).T


def jl_ctranspose(a: Any) -> jax.Array:
    return jnp.conj(jl_array(a)).T


def jl_eq(a: Any, b: Any) -> jax.Array:
    return jl_array(a) == jl_array(b)


def jl_ne(a: Any, b: Any) -> jax.Array:
    return jl_array(a) != jl_array(b)


def jl_lt(a: Any, b: Any) -> jax.Array:
    return jl_array(a) < jl_array(b)


def jl_le(a: Any, b: Any) -> jax.Array:
    return jl_array(a) <= jl_array(b)


def jl_gt(a: Any, b: Any) -> jax.Array:
    return jl_array(a) > jl_array(b)


def jl_ge(a: Any, b: Any) -> jax.Array:
    return jl_array(a) >= jl_array(b)


def jl_and(a: Any, b: Any) -> jax.Array:
    return jnp.logical_and(jl_array(a) != 0, jl_array(b) != 0)


def jl_or(a: Any, b: Any) -> jax.Array:
    return jnp.logical_or(jl_array(a) != 0, jl_array(b) != 0)


def jl_not(a: Any) -> jax.Array:
    return jnp.logical_not(jl_array(a) != 0)


# Builtin shims
def _first_nonsingleton_axis(a: jax.Array) -> int:
    for axis, dim in enumerate(a.shape):
        if dim != 1:
            return axis
    return 0


def fft(x: Any, n: Any = None, dim: Any = None) -> jax.Array:
    a = jl_array(x)
    axis = jl_int(dim) - 1 if dim is not None else _first_nonsingleton_axis(a)
    n_int = jl_int(n) if n is not None else None
    return jnp.fft.fft(a, n=n_int, axis=axis)


def ifft(x: Any, n: Any = None, dim: Any = None) -> jax.Array:
    a = jl_array(x)
    axis = jl_int(dim) - 1 if dim is not None else _first_nonsingleton_axis(a)
    n_int = jl_int(n) if n is not None else None
    return jnp.fft.ifft(a, n=n_int, axis=axis)


def size(x: Any, dim: Any = None) -> Any:
    a = jl_array(x)
    if dim is not None:
        d = jl_int(dim) - 1
        return a.shape[d] if d < a.ndim else 1
    req = nargout()
    if req <= 1:
        return jnp.asarray([[float(s) for s in a.shape]], dtype=jnp.float64)
    return tuple(a.shape[i] if i < a.ndim else 1 for i in range(req))


def zeros(*args: Any) -> jax.Array:
    shape = (jl_int(args[0]), jl_int(args[0])) if len(args) == 1 else tuple(jl_int(a) for a in args)
    return jnp.zeros(shape, dtype=jnp.float64)


def ones(*args: Any) -> jax.Array:
    shape = (jl_int(args[0]), jl_int(args[0])) if len(args) == 1 else tuple(jl_int(a) for a in args)
    return jnp.ones(shape, dtype=jnp.float64)


def eye(*args: Any) -> jax.Array:
    r = jl_int(args[0])
    c = jl_int(args[1]) if len(args) > 1 else r
    return jnp.eye(r, c, dtype=jnp.float64)


def repmat(a: Any, *reps: Any) -> jax.Array:
    return jnp.tile(jl_array(a), tuple(jl_int(r) for r in reps))


def flipud(x: Any) -> jax.Array:
    return jnp.flip(jl_array(x), axis=0)


def fliplr(x: Any) -> jax.Array:
    return jnp.flip(jl_array(x), axis=1)


def cumsum(x: Any, dim: Any = None) -> jax.Array:
    a = jl_array(x)
    axis = jl_int(dim) - 1 if dim is not None else _first_nonsingleton_axis(a)
    return jnp.cumsum(a, axis=axis)


def sum(x: Any, dim: Any = None) -> jax.Array:
    a = jl_array(x)
    axis = jl_int(dim) - 1 if dim is not None else _first_nonsingleton_axis(a)
    return jnp.sum(a, axis=axis, keepdims=True)


def max(a: Any, b: Any = None, dim: Any = None) -> jax.Array:
    aa = jl_array(a)
    if b is not None:
        return jnp.maximum(aa, jl_array(b))
    axis = jl_int(dim) - 1 if dim is not None else _first_nonsingleton_axis(aa)
    return jnp.max(aa, axis=axis, keepdims=True)


def min(a: Any, b: Any = None, dim: Any = None) -> jax.Array:
    aa = jl_array(a)
    if b is not None:
        return jnp.minimum(aa, jl_array(b))
    axis = jl_int(dim) - 1 if dim is not None else _first_nonsingleton_axis(aa)
    return jnp.min(aa, axis=axis, keepdims=True)


def sin(x: Any) -> jax.Array:
    return jnp.sin(jl_array(x))


def cos(x: Any) -> jax.Array:
    return jnp.cos(jl_array(x))


def exp(x: Any) -> jax.Array:
    return jnp.exp(jl_array(x))


def sqrt(x: Any) -> jax.Array:
    return jnp.sqrt(jl_array(x))


def abs(x: Any) -> jax.Array:
    return jnp.abs(jl_array(x))


def real(x: Any) -> jax.Array:
    return jnp.real(jl_array(x))


def imag(x: Any) -> jax.Array:
    return jnp.imag(jl_array(x))


def conj(x: Any) -> jax.Array:
    return jnp.conj(jl_array(x))


def floor(x: Any) -> jax.Array:
    return jnp.floor(jl_array(x))


def mod(x: Any, y: Any) -> jax.Array:
    return jnp.mod(jl_array(x), jl_array(y))


def isreal(x: Any) -> bool:
    return not bool(jnp.iscomplexobj(jl_array(x)))


def linsolve(a: Any, b: Any) -> jax.Array:
    return cast(jax.Array, jnp.linalg.solve(jl_array(a), jl_array(b)))


def linspace(x1: Any, x2: Any, n: int = 100) -> jax.Array:
    return jnp.linspace(x1, x2, int(n)).reshape((1, -1))


def warning(*args: Any) -> None:
    return None


# Fixed-degree differentiable Chebyshev spectral kernels (pure JAX)
def chebpts_jax(n: int, domain: tuple[float, float] = (-1.0, 1.0)) -> jax.Array:
    """2nd-kind Chebyshev nodes on *domain* (ascending order, shape ``(n, 1)``)."""
    a, b = domain
    if n == 1:
        return jnp.asarray([[0.5 * (a + b)]], dtype=jnp.float64)
    m = n - 1
    k = jnp.arange(-m, m + 1, 2, dtype=jnp.float64)
    x_unit = jnp.sin(jnp.pi * k / (2.0 * m)).reshape((n, 1))
    return 0.5 * (b - a) * x_unit + 0.5 * (a + b)


def quadwts_jax(n: int, domain: tuple[float, float] = (-1.0, 1.0)) -> jax.Array:
    """Clenshaw-Curtis quadrature weights on *domain* (shape ``(1, n)``)."""
    a, b = domain
    if n == 1:
        return jnp.asarray([[b - a]], dtype=jnp.float64)
    even_k = jnp.arange(2, n, 2, dtype=jnp.float64)
    c = jnp.concatenate([jnp.array([2.0]), 2.0 / (1.0 - even_k**2)])
    mirror = c[n // 2 - 1 : 0 : -1]
    c_full = jnp.concatenate([c, mirror])
    w = jnp.real(jnp.fft.ifft(c_full))
    w_end = (w[0] / 2.0).reshape((1,))
    w_full = jnp.concatenate([w_end, w[1:], w_end])
    return (0.5 * (b - a)) * w_full.reshape((1, n))


def vals2coeffs_jax(values: Any) -> jax.Array:
    """Differentiable fixed-degree DCT-I Chebyshev transform (values -> coefficients)."""
    v = jl_array(values)
    n = v.shape[0]
    if n <= 1:
        return v
    tmp = jnp.concatenate([v[n - 1 : 0 : -1, :], v[0 : n - 1, :]], axis=0)
    coeffs = jnp.fft.ifft(tmp, axis=0)[:n, :]
    if not jnp.iscomplexobj(v):
        coeffs = jnp.real(coeffs)
    if n > 2:
        coeffs = coeffs.at[1 : n - 1, :].multiply(2.0)
    return coeffs


def coeffs2vals_jax(coeffs: Any) -> jax.Array:
    """Differentiable fixed-degree inverse Chebyshev transform (coefficients -> values)."""
    c = jl_array(coeffs)
    n = c.shape[0]
    if n <= 1:
        return c
    scaled = c.at[1 : n - 1, :].multiply(0.5) if n > 2 else c
    tmp = jnp.concatenate([scaled, scaled[n - 2 : 0 : -1, :]], axis=0)
    vals = jnp.fft.fft(tmp, axis=0)
    if not jnp.iscomplexobj(c):
        vals = jnp.real(vals)
    return vals[n - 1 :: -1, :]


def clenshaw_jax(x: Any, coeffs: Any) -> jax.Array:
    """Differentiable Clenshaw evaluation via ``jax.lax.fori_loop``."""
    x_arr = jl_array(x)
    c = jl_array(coeffs)
    n = c.shape[0]
    if n == 1:
        return jnp.broadcast_to(c[0:1, :], (x_arr.shape[0], c.shape[1]))
    x2 = 2.0 * x_arr
    bk1 = jnp.zeros((x_arr.shape[0], c.shape[1]), dtype=jnp.result_type(x_arr.dtype, c.dtype))
    bk2 = jnp.zeros_like(bk1)

    def body(i: int, carry: tuple[jax.Array, jax.Array]) -> tuple[jax.Array, jax.Array]:
        b1, b2 = carry
        k = n - 1 - i
        bk = c[k, :][None, :] + x2 * b1 - b2
        return (bk, b1)

    bk1, bk2 = jax.lax.fori_loop(0, n - 1, body, (bk1, bk2))
    return cast(jax.Array, c[0:1, :] + 0.5 * x2 * bk1 - bk2)


def diffmat_jax(n: int, order: int = 1, domain: tuple[float, float] = (-1.0, 1.0)) -> jax.Array:
    """Chebyshev collocation differentiation matrix of size ``(n, n)`` on *domain* (ascending)."""
    if order == 0:
        return jnp.eye(n, dtype=jnp.float64)
    if n <= 1:
        return jnp.zeros((n, n), dtype=jnp.float64)

    # Ascending 2nd-kind Chebyshev nodes on [-1, 1]
    x = chebpts_jax(n, (-1.0, 1.0)).reshape(-1)
    c = jnp.ones(n, dtype=jnp.float64)
    c = c.at[0].set(2.0)
    c = c.at[-1].set(2.0)
    c = c * ((-1.0) ** jnp.arange(n, dtype=jnp.float64))

    dx = x[:, None] - x[None, :]
    d1 = (c[:, None] / c[None, :]) / (dx + jnp.eye(n, dtype=jnp.float64))
    d1 = d1 - jnp.diag(jnp.sum(d1, axis=1))

    a, b = domain
    scale = 2.0 / (b - a)
    d1 = d1 * scale
    if order == 1:
        return d1
    out = d1
    for _ in range(order - 1):
        out = out @ d1
    return out
