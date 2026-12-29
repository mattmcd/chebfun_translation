"""Tests verifying Python Array API portability across NumPy, JAX, and a strict Array API shim."""

from __future__ import annotations

from types import SimpleNamespace
from typing import Any

import jax
import jax.numpy as jnp
import numpy as np

from matlab_runtime_numpy.array_api_compat import (
    ARRAY_API_KERNEL_AUDIT,
    chebpts_xp,
    clenshaw_xp,
    coeffs2vals_xp,
    diffmat_xp,
    quadwts_xp,
    ultraspherical_bvp_solve_xp,
    ultraspherical_convert_xp,
    ultraspherical_diff_xp,
    ultraspherical_mult_xp,
    vals2coeffs_xp,
)

jax.config.update("jax_enable_x64", True)


def _make_strict_array_api_ns() -> Any:
    """Construct a minimal Python Array API 2023.12 namespace (no NumPy-only extensions).

    Exposes only standard Array API primitives so any accidental NumPy-only or SciPy-only
    call inside the hot-path kernels fails immediately (mirroring MLX / Array API portability).
    """
    return SimpleNamespace(
        __name__="strict_array_api",
        float64=np.float64,
        int32=np.int32,
        int64=np.int64,
        asarray=np.asarray,
        arange=np.arange,
        zeros=np.zeros,
        ones=np.ones,
        full=np.full,
        eye=np.eye,
        reshape=np.reshape,
        concat=np.concatenate,
        take=np.take,
        where=np.where,
        sin=np.sin,
        real=np.real,
        sum=np.sum,
        broadcast_to=np.broadcast_to,
        result_type=np.result_type,
        isdtype=np.isdtype,
        fft=SimpleNamespace(fft=np.fft.fft, ifft=np.fft.ifft),
        linalg=SimpleNamespace(solve=np.linalg.solve),
    )


def test_core_spectral_kernels_identical_across_numpy_jax_and_strict_array_api() -> None:
    strict_xp = _make_strict_array_api_ns()
    n = 33
    dom = (0.0, 2.0)

    x_np = chebpts_xp(n, dom, xp=np)
    x_jax = chebpts_xp(n, dom, xp=jnp)
    x_strict = chebpts_xp(n, dom, xp=strict_xp)
    np.testing.assert_allclose(np.asarray(x_jax), x_np, rtol=1e-14, atol=1e-14)
    np.testing.assert_allclose(x_strict, x_np, rtol=1e-14, atol=1e-14)

    w_np = quadwts_xp(n, dom, xp=np)
    w_jax = quadwts_xp(n, dom, xp=jnp)
    w_strict = quadwts_xp(n, dom, xp=strict_xp)
    np.testing.assert_allclose(np.asarray(w_jax), w_np, rtol=1e-14, atol=1e-14)
    np.testing.assert_allclose(w_strict, w_np, rtol=1e-14, atol=1e-14)

    # Roundtrip vals2coeffs <-> coeffs2vals and Clenshaw evaluation
    vals_np = np.exp(np.sin(x_np))
    c_np = vals2coeffs_xp(vals_np, xp=np)
    c_jax = vals2coeffs_xp(jnp.asarray(vals_np), xp=jnp)
    c_strict = vals2coeffs_xp(vals_np, xp=strict_xp)
    np.testing.assert_allclose(np.asarray(c_jax), c_np, rtol=1e-13, atol=1e-13)
    np.testing.assert_allclose(c_strict, c_np, rtol=1e-13, atol=1e-13)

    v_back_np = coeffs2vals_xp(c_np, xp=np)
    v_back_jax = coeffs2vals_xp(c_jax, xp=jnp)
    v_back_strict = coeffs2vals_xp(c_strict, xp=strict_xp)
    np.testing.assert_allclose(v_back_np, vals_np, rtol=1e-13, atol=1e-13)
    np.testing.assert_allclose(np.asarray(v_back_jax), vals_np, rtol=1e-13, atol=1e-13)
    np.testing.assert_allclose(v_back_strict, vals_np, rtol=1e-13, atol=1e-13)

    t_eval = np.array([[-0.7], [0.0], [0.4]], dtype=np.float64)
    ev_np = clenshaw_xp(t_eval, c_np, xp=np)
    ev_jax = clenshaw_xp(jnp.asarray(t_eval), c_jax, xp=jnp)
    ev_strict = clenshaw_xp(t_eval, c_strict, xp=strict_xp)
    np.testing.assert_allclose(np.asarray(ev_jax), ev_np, rtol=1e-13, atol=1e-13)
    np.testing.assert_allclose(ev_strict, ev_np, rtol=1e-13, atol=1e-13)

    # Differentiation matrix parity (1st and 2nd order)
    for order in (1, 2):
        d_np = diffmat_xp(n, order, dom, xp=np)
        d_jax = diffmat_xp(n, order, dom, xp=jnp)
        d_strict = diffmat_xp(n, order, dom, xp=strict_xp)
        np.testing.assert_allclose(np.asarray(d_jax), d_np, rtol=1e-12, atol=1e-12)
        np.testing.assert_allclose(d_strict, d_np, rtol=1e-12, atol=1e-12)


def test_ultraspherical_bvp_solve_portable_and_jax_differentiable() -> None:
    """Verify Olver & Townsend ultraS solver across NumPy, strict Array API, and JAX + jax.grad."""
    strict_xp = _make_strict_array_api_ns()
    n = 48
    dom = (0.0, 1.0)
    eps_val = 0.05

    # Solve eps * u'' + u' = 1 on [0, 1], u(0) = u(1) = 0
    bcs = (
        ("left", "dirichlet", 0.0, 1.0, 0.0),
        ("right", "dirichlet", 0.0, 1.0, 0.0),
    )

    def _solve_for_xp(eps_p: Any, xp: Any) -> Any:
        terms = ((2, eps_p), (1, 1.0))
        rhs_t = xp.asarray([1.0], dtype=xp.float64)
        return ultraspherical_bvp_solve_xp(terms, rhs_t, bcs, n, dom, xp=xp)

    c_np = _solve_for_xp(eps_val, np)
    c_strict = _solve_for_xp(eps_val, strict_xp)
    c_jax = _solve_for_xp(jnp.asarray(eps_val, dtype=jnp.float64), jnp)

    np.testing.assert_allclose(c_strict, c_np, rtol=1e-13, atol=1e-13)
    np.testing.assert_allclose(np.asarray(c_jax), c_np, rtol=1e-13, atol=1e-13)

    # Check against exact analytical solution at interior points
    t_pts = np.linspace(-1.0, 1.0, 21).reshape((-1, 1))
    x_pts = 0.5 * (dom[1] - dom[0]) * t_pts + 0.5 * (dom[0] + dom[1])
    u_exact = x_pts - (1.0 - np.exp(-x_pts / eps_val)) / (1.0 - np.exp(-1.0 / eps_val))
    u_ultra = clenshaw_xp(t_pts, c_np, xp=np)
    np.testing.assert_allclose(u_ultra, u_exact, rtol=1e-12, atol=1e-12)

    # Check variable-coefficient multiplication operator: Airy eps*u'' - x*u = 0 on [-1, 1]
    c_x = np.array([0.0, -1.0], dtype=np.float64)  # -x = -T_1(x)
    c_airy = ultraspherical_bvp_solve_xp(
        ((2, 0.05), (0, c_x)),
        np.array([0.0]),
        (("left", "dirichlet", 1.0, 1.0, 0.0), ("right", "dirichlet", 0.0, 1.0, 0.0)),
        48,
        (-1.0, 1.0),
        xp=strict_xp,
    )
    # Cross-check against dense collocation diffmat
    x_c = chebpts_xp(48, (-1.0, 1.0), xp=np)
    d2 = diffmat_xp(48, 2, (-1.0, 1.0), xp=np)
    a_mat = 0.05 * d2 - np.diag(x_c.ravel())
    a_mat[0, :] = 0.0
    a_mat[0, 0] = 1.0
    a_mat[-1, :] = 0.0
    a_mat[-1, -1] = 1.0
    rhs_c = np.zeros((48, 1))
    rhs_c[0, 0] = 1.0
    u_colloc = np.linalg.solve(a_mat, rhs_c)
    u_airy_ultra = coeffs2vals_xp(c_airy, xp=np)
    np.testing.assert_allclose(u_airy_ultra, u_colloc, rtol=1e-11, atol=1e-11)

    # Verify jax.grad through ultraspherical BVP solve w.r.t. eps!
    @jax.jit
    def ultra_midpoint(eps_param: jax.Array) -> jax.Array:
        coeffs = _solve_for_xp(eps_param, jnp)
        return clenshaw_xp(jnp.array([[0.0]]), coeffs, xp=jnp)[0, 0]

    def exact_midpoint(e: jax.Array) -> jax.Array:
        return 0.5 - (1.0 - jnp.exp(-0.5 / e)) / (1.0 - jnp.exp(-1.0 / e))

    e0 = jnp.asarray(eps_val, dtype=jnp.float64)
    np.testing.assert_allclose(float(ultra_midpoint(e0)), float(exact_midpoint(e0)), rtol=1e-12)
    np.testing.assert_allclose(
        float(jax.grad(ultra_midpoint)(e0)),
        float(jax.grad(exact_midpoint)(e0)),
        rtol=1e-10,
        atol=1e-10,
    )

    # Audit registry sanity check
    for kernel_name, meta in ARRAY_API_KERNEL_AUDIT.items():
        assert meta["array_api_compliant"], kernel_name
        assert meta["scipy_free"], kernel_name
        assert meta["jax_grad_ready"], kernel_name
        assert meta["mlx_ready"], kernel_name

    # Sanity check direct operator helpers
    assert ultraspherical_diff_xp(8, 2, (-1.0, 1.0), xp=strict_xp).shape == (8, 8)
    assert ultraspherical_convert_xp(8, 0, 2, xp=strict_xp).shape == (8, 8)
    assert ultraspherical_mult_xp(np.array([1.0, 0.5]), 8, lam=1, xp=strict_xp).shape == (8, 8)
