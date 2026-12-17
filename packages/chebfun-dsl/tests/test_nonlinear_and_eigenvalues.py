"""Tests for Milestone 9 nonlinear BVP and eigenvalue lifting in chebfun-dsl (NumPy + JAX)."""

from __future__ import annotations

from typing import Any

import jax
import jax.numpy as jnp
import numpy as np

import chebfun_target as cb
from chebfun_dsl import (
    BoundaryCondition,
    D,
    Domain,
    EigenvalueProblem,
    NonlinearODEProblem,
    ODEProblem,
    SpectralSolve,
    load_ode_yaml,
)


def test_bratu_nonlinear_bvp_numpy_jax_chebop_and_grad() -> None:
    """Solve Bratu BVP ``u'' + lam * exp(u) = 0`` on [0, 1] with verified jax.grad w.r.t. lam."""
    dom = Domain(0.0, 1.0)
    lam0 = 1.5

    def build_bratu(lam: Any) -> NonlinearODEProblem:
        return NonlinearODEProblem(
            domain=dom,
            residual=lambda x, u, du, d2u, xp: d2u + lam * xp.exp(u),
            bcs=(
                BoundaryCondition.dirichlet("left", 0.0),
                BoundaryCondition.dirichlet("right", 0.0),
            ),
            init=0.0,
            name="bratu",
        )

    sol_np = SpectralSolve(build_bratu(lam0), backend="numpy")
    sol_jax = SpectralSolve(build_bratu(lam0), backend="jax", n=33)

    # Cross-check against translated Chebfun v5 @chebop!
    L = cb.chebop(0.0, 1.0)
    L.op = lambda x, u: cb.diff(u, 2) + lam0 * cb.exp(u)
    L.lbc = 0.0
    L.rbc = 0.0
    u_cb = L.solve(0.0)

    xx = np.linspace(0.0, 1.0, 21).reshape((-1, 1))
    np.testing.assert_allclose(sol_np(xx), u_cb(xx), rtol=1e-11, atol=1e-11)
    np.testing.assert_allclose(np.asarray(sol_jax(xx)), u_cb(xx), rtol=1e-11, atol=1e-11)
    np.testing.assert_allclose(float(sol_jax.integral()), sol_np.integral(), rtol=1e-12)

    # Differentiate nonlinear BVP integral and midpoint w.r.t. lam under jax.jit
    @jax.jit
    def bratu_integral(lam: jax.Array) -> jax.Array:
        return jnp.asarray(SpectralSolve(build_bratu(lam), backend="jax", n=33).integral())

    @jax.jit
    def bratu_mid(lam: jax.Array) -> jax.Array:
        s = SpectralSolve(build_bratu(lam), backend="jax", n=33)
        return jnp.asarray(s(jnp.array([[0.5]]))[0, 0])

    lam_j = jnp.asarray(lam0, dtype=jnp.float64)
    g_int_jax = float(jax.grad(bratu_integral)(lam_j))
    g_mid_jax = float(jax.grad(bratu_mid)(lam_j))

    h = 1e-6
    fd_int = (
        SpectralSolve(build_bratu(lam0 + h), backend="numpy").integral()
        - SpectralSolve(build_bratu(lam0 - h), backend="numpy").integral()
    ) / (2.0 * h)
    fd_mid = (
        float(SpectralSolve(build_bratu(lam0 + h), backend="numpy")(0.5)[0, 0])
        - float(SpectralSolve(build_bratu(lam0 - h), backend="numpy")(0.5)[0, 0])
    ) / (2.0 * h)
    np.testing.assert_allclose(g_int_jax, fd_int, rtol=1e-7, atol=1e-7)
    np.testing.assert_allclose(g_mid_jax, fd_mid, rtol=1e-7, atol=1e-7)

    # YAML nonlinear BVP roundtrip + jax.grad
    bratu_yaml = """
name: bratu_yaml
kind: nonlinear_bvp
domain: [0.0, 1.0]
params:
  lam: 1.5
residual: d2u + lam * exp(u)
init: 0.0
bcs:
  - at: left
    kind: dirichlet
    value: 0.0
  - at: right
    kind: dirichlet
    value: 0.0
"""
    prob_yaml = load_ode_yaml(bratu_yaml)
    assert isinstance(prob_yaml, NonlinearODEProblem)
    sol_yaml = SpectralSolve(prob_yaml, backend="numpy")
    np.testing.assert_allclose(sol_yaml.integral(), sol_np.integral(), rtol=1e-12)

    def yaml_bratu_int(lam: jax.Array) -> jax.Array:
        p = load_ode_yaml(bratu_yaml, params={"lam": lam})
        assert isinstance(p, NonlinearODEProblem)
        return jnp.asarray(SpectralSolve(p, backend="jax", n=33).integral())

    np.testing.assert_allclose(
        float(jax.grad(yaml_bratu_int)(lam_j)), g_int_jax, rtol=1e-11, atol=1e-11
    )


def test_quantum_harmonic_oscillator_eigenvalues_and_jax_grad() -> None:
    """Verify ``-u'' + alpha * x^2 * u = lambda * u`` eigenvalues & exact Hellmann-Feynman grad."""
    dom = Domain(-6.0, 6.0)
    alpha0 = 1.5

    def build_qho(alpha: Any) -> EigenvalueProblem:
        op = -(D(dom) ** 2) + (lambda x, a=alpha: a * (x**2))
        return EigenvalueProblem(
            domain=dom,
            operator=op,
            bcs=(
                BoundaryCondition.dirichlet("left", 0.0),
                BoundaryCondition.dirichlet("right", 0.0),
            ),
            k=4,
            which="SM",
            name="quantum_harmonic_oscillator",
        )

    sol_np = SpectralSolve(build_qho(alpha0), backend="numpy", n=55)
    sol_jax = SpectralSolve(build_qho(alpha0), backend="jax", n=55)

    # Exact QHO spectrum on (-inf, inf): lambda_m = (2*m + 1) * sqrt(alpha)
    exact_eigs = np.array([(2 * m + 1) * np.sqrt(alpha0) for m in range(4)], dtype=np.float64)
    np.testing.assert_allclose(sol_np.eigenvalues, exact_eigs, rtol=1e-9, atol=1e-9)
    np.testing.assert_allclose(
        np.asarray(sol_jax.eigenvalues), sol_np.eigenvalues, rtol=1e-11, atol=1e-11
    )

    # Exact Hellmann-Feynman derivatives: d(lambda_m)/d(alpha) = (2*m + 1) / (2 * sqrt(alpha))
    @jax.jit
    def eig_k(alpha: jax.Array, idx: int) -> jax.Array:
        s = SpectralSolve(build_qho(alpha), backend="jax", n=55)
        return jnp.asarray(s.eigenvalues[idx])

    a_j = jnp.asarray(alpha0, dtype=jnp.float64)
    for m in range(3):
        grad_m = float(jax.grad(lambda a, _m=m: eig_k(a, _m))(a_j))
        exact_grad_m = (2 * m + 1) / (2.0 * np.sqrt(alpha0))
        np.testing.assert_allclose(grad_m, exact_grad_m, rtol=1e-8, atol=1e-8)

    # YAML eigenvalue roundtrip + jax.grad
    qho_yaml = """
name: qho_yaml
kind: eigenvalue
domain: [-6.0, 6.0]
params:
  alpha: 1.5
operator:
  - order: 2
    coeff: -1.0
  - order: 0
    coeff: alpha * x**2
bcs:
  - at: left
    kind: dirichlet
    value: 0.0
  - at: right
    kind: dirichlet
    value: 0.0
k: 4
which: SM
"""
    prob_y = load_ode_yaml(qho_yaml)
    assert isinstance(prob_y, EigenvalueProblem)
    sol_y = SpectralSolve(prob_y, backend="numpy", n=55)
    np.testing.assert_allclose(sol_y.eigenvalues, exact_eigs, rtol=1e-9, atol=1e-9)
    assert len(sol_y.eigenfunctions) == 4

    def yaml_ground_state(alpha: jax.Array) -> jax.Array:
        p = load_ode_yaml(qho_yaml, params={"alpha": alpha})
        assert isinstance(p, EigenvalueProblem)
        return jnp.asarray(SpectralSolve(p, backend="jax", n=55).eigenvalues[0])

    np.testing.assert_allclose(
        float(jax.grad(yaml_ground_state)(a_j)),
        1.0 / (2.0 * np.sqrt(alpha0)),
        rtol=1e-8,
        atol=1e-8,
    )


def test_neumann_eigenvalues_and_ultraspherical_dsl_method() -> None:
    """Verify Neumann-Dirichlet eigenvalues and method='ultraspherical' on NumPy + JAX."""
    # -u'' = lambda * u on [0, pi], u'(0) = 0, u(pi) = 0 => lambda_m = (m + 0.5)^2
    dom_pi = Domain(0.0, float(np.pi))
    prob_nd = EigenvalueProblem(
        domain=dom_pi,
        operator=-(D(dom_pi) ** 2),
        bcs=(
            BoundaryCondition.neumann("left", 0.0),
            BoundaryCondition.dirichlet("right", 0.0),
        ),
        k=4,
        which="SM",
        name="neumann_dirichlet_sturm_liouville",
    )
    exact_nd = np.array([(m + 0.5) ** 2 for m in range(4)], dtype=np.float64)
    sol_nd_np = SpectralSolve(prob_nd, backend="numpy", n=35)
    sol_nd_jax = SpectralSolve(prob_nd, backend="jax", n=35)
    np.testing.assert_allclose(sol_nd_np.eigenvalues, exact_nd, rtol=1e-11, atol=1e-11)
    np.testing.assert_allclose(np.asarray(sol_nd_jax.eigenvalues), exact_nd, rtol=1e-11, atol=1e-11)

    # Verify method="ultraspherical" on linear BVP in both NumPy & JAX + jax.grad
    dom01 = Domain(0.0, 1.0)

    def build_bl(eps_p: Any) -> ODEProblem:
        return ODEProblem(
            domain=dom01,
            operator=eps_p * (D(dom01) ** 2) + D(dom01),
            rhs=1.0,
            bcs=(
                BoundaryCondition.dirichlet("left", 0.0),
                BoundaryCondition.dirichlet("right", 0.0),
            ),
            name="boundary_layer_ultraS",
        )

    s_np = SpectralSolve(build_bl(0.04), backend="numpy", method="ultraspherical")
    s_jax = SpectralSolve(build_bl(0.04), backend="jax", n=48, method="ultraspherical")
    exact_int = 0.5 - 1.0 / (1.0 - np.exp(-1.0 / 0.04)) + 0.04
    np.testing.assert_allclose(s_np.integral(), exact_int, rtol=1e-12)
    np.testing.assert_allclose(float(s_jax.integral()), exact_int, rtol=1e-12)

    e0 = jnp.asarray(0.04, dtype=jnp.float64)
    g_ultra = float(
        jax.grad(
            lambda e: jnp.asarray(
                SpectralSolve(build_bl(e), backend="jax", n=48, method="ultraspherical").integral()
            )
        )(e0)
    )
    g_exact = float(
        jax.grad(lambda e: 0.5 - 1.0 / (1.0 - jnp.exp(-1.0 / e)) + e)(e0)
    )
    np.testing.assert_allclose(g_ultra, g_exact, rtol=1e-10, atol=1e-10)
