"""Python Array-API-portable hot-path spectral kernels (NumPy / JAX / MLX compatible).

Every kernel in this module is purely functional (zero in-place array mutation, zero
SciPy-only escapes) and parameterized over an Array-API namespace ``xp`` (defaulting
to NumPy or inferred via ``__array_namespace__``). This lets ``matlab-runtime-numpy``,
``matlab-backends`` (``jax_runtime``), ``chebfun-dsl``, and future MLX backends share
a single mathematically verified specification for:

- ``chebpts_xp``: 2nd-kind Chebyshev nodes on ``[a, b]``
- ``quadwts_xp``: Clenshaw-Curtis quadrature weights on ``[a, b]``
- ``vals2coeffs_xp`` / ``coeffs2vals_xp``: FFT-based Chebyshev transforms (DCT-I)
- ``clenshaw_xp``: Clenshaw evaluation of Chebyshev expansions
- ``diffmat_xp``: Chebyshev collocation differentiation matrices
- ``ultraspherical_diff_xp`` / ``ultraspherical_convert_xp`` / ``ultraspherical_mult_xp``
  / ``ultraspherical_bvp_solve_xp``: Olver & Townsend ultraspherical (``ultraS``)
  spectral operators and BVP solves.
"""

from __future__ import annotations

import math
from collections.abc import Sequence
from typing import Any

import numpy as np


def get_xp(*arrays: Any) -> Any:
    """Return the Array-API namespace for *arrays*, defaulting to NumPy."""
    for arr in arrays:
        ns_fn = getattr(arr, "__array_namespace__", None)
        if callable(ns_fn):
            try:
                return ns_fn()
            except Exception:
                pass
    return np


def is_array_api_object(x: Any) -> bool:
    """True if *x* exposes the Python Array API ``__array_namespace__`` protocol."""
    return hasattr(x, "__array_namespace__")


def _is_jax_ns(xp: Any) -> bool:
    return str(getattr(xp, "__name__", "")).startswith("jax")


def _concat(arrays: Sequence[Any], axis: int, xp: Any) -> Any:
    if hasattr(xp, "concat"):
        return xp.concat(tuple(arrays), axis=axis)
    return xp.concatenate(tuple(arrays), axis=axis)


def _to_2d(x: Any, xp: Any) -> Any:
    arr = xp.asarray(x)
    if arr.ndim == 0:
        return xp.reshape(arr, (1, 1))
    if arr.ndim == 1:
        return xp.reshape(arr, (1, arr.shape[0]))
    return arr


def _is_complex_arr(arr: Any, xp: Any) -> bool:
    is_cplx = getattr(xp, "isdtype", None)
    if callable(is_cplx):
        try:
            return bool(is_cplx(arr.dtype, "complex floating"))
        except Exception:
            pass
    dtype_str = str(getattr(arr, "dtype", ""))
    return "complex" in dtype_str


def _diag_from_1d(vec: Any, k: int, xp: Any) -> Any:
    """Build a 2D square matrix with *vec* on diagonal *k* using pure Array API ops."""
    m = vec.shape[0]
    n = m + abs(k)
    idx = xp.arange(n, dtype=xp.int32)
    row = xp.reshape(idx, (n, 1))
    col = xp.reshape(idx, (1, n))
    mask = (col - row) == k
    if k >= 0:
        padded = _concat([vec, xp.zeros((k,), dtype=vec.dtype)], axis=0, xp=xp)
        vals = xp.reshape(padded, (n, 1))
    else:
        padded = _concat([xp.zeros((-k,), dtype=vec.dtype), vec], axis=0, xp=xp)
        vals = xp.reshape(padded, (n, 1))
    return xp.where(mask, vals, xp.zeros((n, n), dtype=vec.dtype))


# ---------------------------------------------------------------------------
# 1. Chebyshev nodes & Clenshaw-Curtis quadrature weights
# ---------------------------------------------------------------------------


def chebpts_xp(
    n: int,
    domain: tuple[float, float] = (-1.0, 1.0),
    *,
    xp: Any = None,
) -> Any:
    """2nd-kind Chebyshev nodes on *domain* in ascending order, shape ``(n, 1)``."""
    ns = np if xp is None else xp
    a, b = float(domain[0]), float(domain[1])
    if n <= 0:
        return ns.zeros((0, 1), dtype=ns.float64)
    if n == 1:
        return ns.asarray([[0.5 * (a + b)]], dtype=ns.float64)
    m = n - 1
    k = ns.arange(-m, m + 1, 2, dtype=ns.float64)
    x_unit = ns.reshape(ns.sin((math.pi / (2.0 * m)) * k), (n, 1))
    return (0.5 * (b - a)) * x_unit + (0.5 * (a + b))


def quadwts_xp(
    n: int,
    domain: tuple[float, float] = (-1.0, 1.0),
    *,
    xp: Any = None,
) -> Any:
    """Clenshaw-Curtis quadrature weights on *domain*, shape ``(1, n)``."""
    ns = np if xp is None else xp
    a, b = float(domain[0]), float(domain[1])
    if n <= 0:
        return ns.zeros((1, 0), dtype=ns.float64)
    if n == 1:
        return ns.asarray([[b - a]], dtype=ns.float64)
    even_k = ns.arange(2, n, 2, dtype=ns.float64)
    c = _concat([ns.asarray([2.0], dtype=ns.float64), 2.0 / (1.0 - even_k * even_k)], 0, ns)
    mirror_idx = ns.arange(n // 2 - 1, 0, -1, dtype=ns.int32)
    mirror = ns.take(c, mirror_idx, axis=0) if hasattr(ns, "take") else c[n // 2 - 1 : 0 : -1]
    c_full = _concat([c, mirror], 0, ns)
    w = ns.real(ns.fft.ifft(c_full))
    w_end = ns.reshape(w[0] * 0.5, (1,))
    w_full = _concat([w_end, w[1:], w_end], 0, ns)
    return (0.5 * (b - a)) * ns.reshape(w_full, (1, n))


# ---------------------------------------------------------------------------
# 2. Chebyshev transforms: vals2coeffs & coeffs2vals (functional, no mutation)
# ---------------------------------------------------------------------------


def vals2coeffs_xp(values: Any, *, xp: Any = None) -> Any:
    """Functional DCT-I Chebyshev transform mapping nodal values -> Chebyshev coefficients."""
    ns = get_xp(values) if xp is None else xp
    v = _to_2d(values, ns)
    n = v.shape[0]
    if n <= 1:
        return v
    rev_idx = ns.arange(n - 1, 0, -1, dtype=ns.int32)
    v_rev = ns.take(v, rev_idx, axis=0) if hasattr(ns, "take") else v[n - 1 : 0 : -1, :]
    tmp = _concat([v_rev, v[0 : n - 1, :]], axis=0, xp=ns)
    coeffs = ns.fft.ifft(tmp, axis=0)[:n, :]
    if not _is_complex_arr(v, ns):
        coeffs = ns.real(coeffs)
    if n > 2:
        idx = ns.arange(n, dtype=ns.int32)
        scale = ns.where((idx > 0) & (idx < n - 1), 2.0, 1.0)
        coeffs = coeffs * ns.reshape(scale, (n, 1))
    return coeffs


def coeffs2vals_xp(coeffs: Any, *, xp: Any = None) -> Any:
    """Functional inverse Chebyshev transform mapping Chebyshev coefficients -> nodal values."""
    ns = get_xp(coeffs) if xp is None else xp
    c = _to_2d(coeffs, ns)
    n = c.shape[0]
    if n <= 1:
        return c
    if n > 2:
        idx = ns.arange(n, dtype=ns.int32)
        scale = ns.where((idx > 0) & (idx < n - 1), 0.5, 1.0)
        scaled = c * ns.reshape(scale, (n, 1))
    else:
        scaled = c
    rev_idx = ns.arange(n - 2, 0, -1, dtype=ns.int32)
    tail = ns.take(scaled, rev_idx, axis=0) if hasattr(ns, "take") else scaled[n - 2 : 0 : -1, :]
    tmp = _concat([scaled, tail], axis=0, xp=ns)
    vals = ns.fft.fft(tmp, axis=0)
    if not _is_complex_arr(c, ns):
        vals = ns.real(vals)
    out_idx = ns.arange(n - 1, -1, -1, dtype=ns.int32)
    return ns.take(vals, out_idx, axis=0) if hasattr(ns, "take") else vals[n - 1 :: -1, :]


# ---------------------------------------------------------------------------
# 3. Clenshaw evaluation
# ---------------------------------------------------------------------------


def clenshaw_xp(x: Any, coeffs: Any, *, xp: Any = None) -> Any:
    """Evaluate Chebyshev expansion ``sum_k c_k T_k(x)`` via Clenshaw's recurrence."""
    ns = get_xp(x, coeffs) if xp is None else xp
    x_arr = _to_2d(x, ns)
    c = _to_2d(coeffs, ns)
    n = c.shape[0]
    if n == 0:
        return ns.zeros((x_arr.shape[0], c.shape[1]), dtype=c.dtype)
    if n == 1:
        return ns.broadcast_to(c[0:1, :], (x_arr.shape[0], c.shape[1]))
    x2 = 2.0 * x_arr
    dtype = ns.result_type(x_arr.dtype, c.dtype)
    bk1 = ns.zeros((x_arr.shape[0], c.shape[1]), dtype=dtype)
    bk2 = ns.zeros((x_arr.shape[0], c.shape[1]), dtype=dtype)

    if _is_jax_ns(ns):
        import jax

        def _body(i: int, carry: tuple[Any, Any]) -> tuple[Any, Any]:
            b1, b2 = carry
            k = n - 1 - i
            bk = ns.reshape(c[k, :], (1, c.shape[1])) + x2 * b1 - b2
            return (bk, b1)

        bk1, bk2 = jax.lax.fori_loop(0, n - 1, _body, (bk1, bk2))
    else:
        for k in range(n - 1, 0, -1):
            bk = c[k : k + 1, :] + x2 * bk1 - bk2
            bk2 = bk1
            bk1 = bk
    return c[0:1, :] + 0.5 * x2 * bk1 - bk2


# ---------------------------------------------------------------------------
# 4. Chebyshev collocation differentiation matrix
# ---------------------------------------------------------------------------


def diffmat_xp(
    n: int,
    order: int = 1,
    domain: tuple[float, float] = (-1.0, 1.0),
    *,
    xp: Any = None,
) -> Any:
    """Chebyshev collocation differentiation matrix of size ``(n, n)`` on *domain*."""
    ns = np if xp is None else xp
    if order == 0:
        return ns.eye(n, dtype=ns.float64)
    if n <= 1:
        return ns.zeros((n, n), dtype=ns.float64)

    x = ns.reshape(chebpts_xp(n, (-1.0, 1.0), xp=ns), (n,))
    idx = ns.arange(n, dtype=ns.int32)
    c_mag = ns.where((idx == 0) | (idx == n - 1), 2.0, 1.0)
    signs = ns.where((idx % 2) == 0, 1.0, -1.0)
    c = c_mag * signs

    dx = ns.reshape(x, (n, 1)) - ns.reshape(x, (1, n))
    eye_n = ns.eye(n, dtype=ns.float64)
    d1 = (ns.reshape(c, (n, 1)) / ns.reshape(c, (1, n))) / (dx + eye_n)
    row_sums = ns.sum(d1, axis=1)
    d1 = d1 - _diag_from_1d(row_sums, 0, ns)

    a, b = float(domain[0]), float(domain[1])
    d1 = d1 * (2.0 / (b - a))
    if order == 1:
        return d1
    out = d1
    for _ in range(order - 1):
        out = out @ d1
    return out


# ---------------------------------------------------------------------------
# 5. Ultraspherical (ultraS) banded spectral operators & BVP solver
# ---------------------------------------------------------------------------


def ultraspherical_diff_xp(
    n: int,
    order: int = 1,
    domain: tuple[float, float] = (-1.0, 1.0),
    *,
    xp: Any = None,
) -> Any:
    """Ultraspherical differentiation matrix ``D^(order): T -> C^(order)`` on *domain*.

    Matches Olver & Townsend (2013) / Chebfun ``@ultraS/diffmat``:
    ``(D^(m))_{k-m, k} = (2/(b-a))^m * 2^(m-1) * (m-1)! * k`` for ``k = m..n-1``.
    """
    ns = np if xp is None else xp
    if order == 0:
        return ns.eye(n, dtype=ns.float64)
    if order >= n:
        return ns.zeros((n, n), dtype=ns.float64)
    a, b = float(domain[0]), float(domain[1])
    dom_scale = (2.0 / (b - a)) ** order
    prefactor = dom_scale * (2.0 ** (order - 1)) * float(math.factorial(order - 1))
    diag_vals = prefactor * ns.arange(order, n, dtype=ns.float64)
    return _diag_from_1d(diag_vals, order, ns)


def ultraspherical_convert_xp(
    n: int,
    lam_from: int = 0,
    lam_to: int = 1,
    *,
    xp: Any = None,
) -> Any:
    """Ultraspherical basis conversion matrix ``S_{lam_from -> lam_to}`` of size ``(n, n)``."""
    ns = np if xp is None else xp
    if lam_to < lam_from:
        msg = f"Expected lam_to >= lam_from, got {lam_from} -> {lam_to}"
        raise ValueError(msg)
    out = ns.eye(n, dtype=ns.float64)
    for lam in range(lam_from, lam_to):
        idx = ns.arange(n, dtype=ns.float64)
        if lam == 0:
            main = ns.where(idx == 0.0, 1.0, 0.5)
            step = _diag_from_1d(main, 0, ns)
            if n > 2:
                super2 = ns.full((n - 2,), -0.5, dtype=ns.float64)
                step = step + _diag_from_1d(super2, 2, ns)
        else:
            lam_f = float(lam)
            main = lam_f / (lam_f + idx)
            step = _diag_from_1d(main, 0, ns)
            if n > 2:
                k_sup = ns.arange(n - 2, dtype=ns.float64)
                super2 = -lam_f / (lam_f + k_sup + 2.0)
                step = step + _diag_from_1d(super2, 2, ns)
        out = step @ out
    return out


def ultraspherical_mult_xp(
    coeffs_t: Any,
    n: int,
    lam: int = 0,
    *,
    xp: Any = None,
) -> Any:
    """Multiplication matrix ``M_lam[a]`` in ``T`` (``lam=0``) or ``C^(lam)`` basis.

    Uses pure Array-API Clenshaw matrix recurrence on the tridiagonal Jacobi
    multiplication-by-``x`` operator ``X_lam`` so variable-coefficient operators
    are 100% functional and differentiable with ``jax.grad``.
    """
    ns = get_xp(coeffs_t) if xp is None else xp
    c = ns.reshape(ns.asarray(coeffs_t), (-1,))
    m = c.shape[0]
    eye_n = ns.eye(n, dtype=ns.result_type(c.dtype, ns.float64))
    if m == 0:
        return ns.zeros((n, n), dtype=eye_n.dtype)
    if m == 1:
        return c[0] * eye_n

    # Build tridiagonal multiplication-by-x operator X_lam on C^(lam)
    if lam == 0:
        if n > 1:
            sub_idx = ns.arange(n - 1, dtype=ns.int32)
            sub = ns.where(sub_idx == 0, 1.0, 0.5)
            sup = ns.full((n - 1,), 0.5, dtype=ns.float64)
            x_mat = _diag_from_1d(sub, -1, ns) + _diag_from_1d(sup, 1, ns)
        else:
            x_mat = ns.zeros((n, n), dtype=ns.float64)
    else:
        lam_f = float(lam)
        if n > 1:
            k_sub = ns.arange(1, n, dtype=ns.float64)
            sub = k_sub / (2.0 * (k_sub - 1.0 + lam_f))
            k_sup = ns.arange(0, n - 1, dtype=ns.float64)
            sup = (k_sup + 2.0 * lam_f) / (2.0 * (k_sup + 1.0 + lam_f))
            x_mat = _diag_from_1d(sub, -1, ns) + _diag_from_1d(sup, 1, ns)
        else:
            x_mat = ns.zeros((n, n), dtype=ns.float64)

    # Clenshaw matrix evaluation of sum_{k=0}^{m-1} c_k T_k(X_lam)
    x2 = 2.0 * x_mat
    bk1 = ns.zeros((n, n), dtype=eye_n.dtype)
    bk2 = ns.zeros((n, n), dtype=eye_n.dtype)
    for k in range(m - 1, 0, -1):
        bk = c[k] * eye_n + x2 @ bk1 - bk2
        bk2 = bk1
        bk1 = bk
    return c[0] * eye_n + x_mat @ bk1 - bk2


def ultraspherical_bvp_solve_xp(
    terms: Sequence[tuple[int, Any]],
    rhs_coeffs_t: Any,
    bcs: Sequence[tuple[str, str, Any, Any, Any]],
    n: int,
    domain: tuple[float, float] = (-1.0, 1.0),
    *,
    xp: Any = None,
) -> Any:
    """Solve a linear 1D BVP via Olver & Townsend ultraspherical spectral method.

    Parameters
    ----------
    terms:
        Sequence of ``(order, coeff_t)`` pairs where ``coeff_t`` is a scalar or 1D
        Chebyshev-T coefficient vector of ``a_k(x)``.
    rhs_coeffs_t:
        Chebyshev-T coefficients of the right-hand side ``f(x)`` (length ``<= n``).
    bcs:
        Sequence of ``(at, kind, value, alpha, beta)`` boundary conditions where
        ``at`` is ``'left'`` or ``'right'`` and ``kind`` is ``'dirichlet'``,
        ``'neumann'``, or ``'robin'``.
    n:
        Number of Chebyshev coefficients to solve for.
    domain:
        Physical interval ``(a, b)``.

    Returns
    -------
    Chebyshev-T coefficient vector of shape ``(n, 1)``.
    """
    ns = np if xp is None else xp
    max_order = max((order for order, _ in terms), default=0)
    a, b = float(domain[0]), float(domain[1])
    inv_half_len = 2.0 / (b - a)

    op_mat = ns.zeros((n, n), dtype=ns.float64)
    for order, coeff_t in terms:
        d_mat = ultraspherical_diff_xp(n, order, domain, xp=ns)
        s_mat = ultraspherical_convert_xp(n, order, max_order, xp=ns)
        c_arr = ns.asarray(coeff_t)
        if c_arr.ndim == 0 or c_arr.size == 1:
            op_mat = op_mat + ns.reshape(c_arr, ())[()] * (s_mat @ d_mat)
        else:
            m_mat = ultraspherical_mult_xp(c_arr, n, lam=order, xp=ns)
            op_mat = op_mat + s_mat @ (m_mat @ d_mat)

    rhs_arr = ns.reshape(ns.asarray(rhs_coeffs_t), (-1,))
    if rhs_arr.shape[0] < n:
        pad = ns.zeros((n - rhs_arr.shape[0],), dtype=rhs_arr.dtype)
        rhs_arr = _concat([rhs_arr, pad], 0, ns)
    else:
        rhs_arr = rhs_arr[:n]
    s_rhs = ultraspherical_convert_xp(n, 0, max_order, xp=ns)
    rhs_ultra = s_rhs @ ns.reshape(rhs_arr, (n, 1))

    # Build boundary condition rows in Chebyshev-T coefficient space:
    # T_k(-1) = (-1)^k, T_k(+1) = 1
    # T_k'(-1) = (-1)^(k-1) * k^2 * (2/(b-a)), T_k'(+1) = k^2 * (2/(b-a))
    k_idx = ns.arange(n, dtype=ns.float64)
    alt = ns.where((ns.arange(n, dtype=ns.int32) % 2) == 0, 1.0, -1.0)
    ones = ns.ones((n,), dtype=ns.float64)
    k2 = k_idx * k_idx

    bc_rows: list[Any] = []
    bc_vals: list[Any] = []
    for at, kind, val, alpha, beta in bcs:
        is_left = at == "left"
        eval_row = alt if is_left else ones
        deriv_row = ((-alt) * k2 if is_left else k2) * inv_half_len
        if kind == "dirichlet":
            row = eval_row
        elif kind == "neumann":
            row = deriv_row
        else:
            row = alpha * eval_row + beta * deriv_row
        bc_rows.append(ns.reshape(row, (1, n)))
        bc_vals.append(ns.reshape(ns.asarray(val, dtype=ns.float64), (1, 1)))

    n_bc = len(bc_rows)
    if n_bc > 0:
        sys_mat = _concat([*bc_rows, op_mat[: n - n_bc, :]], axis=0, xp=ns)
        sys_rhs = _concat([*bc_vals, rhs_ultra[: n - n_bc, :]], axis=0, xp=ns)
    else:
        sys_mat = op_mat
        sys_rhs = rhs_ultra

    return ns.linalg.solve(sys_mat, sys_rhs)


ARRAY_API_KERNEL_AUDIT: dict[str, dict[str, Any]] = {
    "chebpts_xp": {
        "ops": ("arange", "sin", "reshape", "asarray"),
        "array_api_compliant": True,
        "scipy_free": True,
        "jax_grad_ready": True,
        "mlx_ready": True,
    },
    "quadwts_xp": {
        "ops": ("arange", "concat", "take", "fft.ifft", "real", "reshape"),
        "array_api_compliant": True,
        "scipy_free": True,
        "jax_grad_ready": True,
        "mlx_ready": True,
    },
    "vals2coeffs_xp": {
        "ops": ("arange", "take", "concat", "fft.ifft", "real", "where", "reshape"),
        "array_api_compliant": True,
        "scipy_free": True,
        "jax_grad_ready": True,
        "mlx_ready": True,
    },
    "coeffs2vals_xp": {
        "ops": ("arange", "take", "concat", "fft.fft", "real", "where", "reshape"),
        "array_api_compliant": True,
        "scipy_free": True,
        "jax_grad_ready": True,
        "mlx_ready": True,
    },
    "clenshaw_xp": {
        "ops": ("zeros", "broadcast_to", "result_type", "reshape"),
        "array_api_compliant": True,
        "scipy_free": True,
        "jax_grad_ready": True,
        "mlx_ready": True,
    },
    "diffmat_xp": {
        "ops": ("eye", "arange", "where", "reshape", "sum", "matmul"),
        "array_api_compliant": True,
        "scipy_free": True,
        "jax_grad_ready": True,
        "mlx_ready": True,
    },
    "ultraspherical_bvp_solve_xp": {
        "ops": (
            "eye",
            "zeros",
            "ones",
            "full",
            "arange",
            "where",
            "concat",
            "matmul",
            "linalg.solve",
        ),
        "array_api_compliant": True,
        "scipy_free": True,
        "jax_grad_ready": True,
        "mlx_ready": True,
    },
}

__all__ = [
    "ARRAY_API_KERNEL_AUDIT",
    "chebpts_xp",
    "clenshaw_xp",
    "coeffs2vals_xp",
    "diffmat_xp",
    "get_xp",
    "is_array_api_object",
    "quadwts_xp",
    "ultraspherical_bvp_solve_xp",
    "ultraspherical_convert_xp",
    "ultraspherical_diff_xp",
    "ultraspherical_mult_xp",
    "vals2coeffs_xp",
]
