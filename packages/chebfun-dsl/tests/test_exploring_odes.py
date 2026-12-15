"""End-to-end Exploring ODEs BVP tests on NumPy & JAX backends with verified jax.grad."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import jax
import jax.numpy as jnp
import numpy as np

from chebfun_dsl import (
    BoundaryCondition,
    ChebFun,
    D,
    Domain,
    ODEProblem,
    SpectralSolve,
    load_ode_yaml,
)


def _advection_diffusion_exact(x: Any, eps: Any, xp: Any = np) -> Any:
    """Exact solution of ``eps * u'' + u' = 1`` on ``[0, 1]``, ``u(0) = u(1) = 0``."""
    return x - (1.0 - xp.exp(-x / eps)) / (1.0 - xp.exp(-1.0 / eps))


def _advection_diffusion_exact_integral(eps: Any, xp: Any = np) -> Any:
    """Exact integral ``int_0^1 u(x; eps) dx = 1/2 - 1/(1 - exp(-1/eps)) + eps``."""
    return 0.5 - 1.0 / (1.0 - xp.exp(-1.0 / eps)) + eps


def test_exploring_odes_advection_diffusion_numpy_jax_and_grad() -> None:
    """Solve ``eps * u'' + u' = 1`` on [0, 1] via Python DSL on both NumPy and JAX."""
    dom = Domain(0.0, 1.0)
    eps_val = 0.05

    def build_problem(eps_param: Any) -> ODEProblem:
        op = eps_param * (D(dom) ** 2) + D(dom)
        return ODEProblem(
            domain=dom,
            operator=op,
            rhs=1.0,
            bcs=(
                BoundaryCondition.dirichlet("left", 0.0),
                BoundaryCondition.dirichlet("right", 0.0),
            ),
            name="advection_diffusion",
        )

    prob_np = build_problem(eps_val)
    sol_np = SpectralSolve(prob_np, backend="numpy")  # Adaptive via translated standardChop
    sol_jax = SpectralSolve(prob_np, backend="jax", n=65)

    xx = np.linspace(0.0, 1.0, 51).reshape((-1, 1))
    u_exact = _advection_diffusion_exact(xx, eps_val, np)
    u_np = sol_np(xx)
    u_jax = np.asarray(sol_jax(xx))

    # Both backends match analytical solution and each other to machine precision
    np.testing.assert_allclose(u_np, u_exact, rtol=1e-12, atol=1e-12)
    np.testing.assert_allclose(u_jax, u_exact, rtol=1e-12, atol=1e-12)
    np.testing.assert_allclose(u_jax, u_np, rtol=1e-12, atol=1e-12)

    # Integral parity
    int_exact = float(_advection_diffusion_exact_integral(eps_val, np))
    np.testing.assert_allclose(sol_np.integral(), int_exact, rtol=1e-12, atol=1e-12)
    np.testing.assert_allclose(float(sol_jax.integral()), int_exact, rtol=1e-12, atol=1e-12)

    # End-to-end jax.grad of integral and midpoint value w.r.t. eps
    @jax.jit
    def solve_integral(eps_param: jax.Array) -> jax.Array:
        return jnp.asarray(SpectralSolve(build_problem(eps_param), backend="jax", n=65).integral())

    @jax.jit
    def solve_midpoint(eps_param: jax.Array) -> jax.Array:
        sol = SpectralSolve(build_problem(eps_param), backend="jax", n=65)
        return jnp.asarray(sol(jnp.array([[0.5]]))[0, 0])

    eps_jax = jnp.asarray(eps_val, dtype=jnp.float64)
    grad_int_jax = float(jax.grad(solve_integral)(eps_jax))
    grad_int_exact = float(
        jax.grad(lambda e: _advection_diffusion_exact_integral(e, jnp))(eps_jax)
    )
    np.testing.assert_allclose(grad_int_jax, grad_int_exact, rtol=1e-10, atol=1e-10)

    # Central finite difference cross-check on NumPy backend
    h = 1e-6
    fd_int = (
        SpectralSolve(build_problem(eps_val + h), backend="numpy").integral()
        - SpectralSolve(build_problem(eps_val - h), backend="numpy").integral()
    ) / (2.0 * h)
    np.testing.assert_allclose(grad_int_jax, fd_int, rtol=1e-7, atol=1e-7)

    grad_mid_jax = float(jax.grad(solve_midpoint)(eps_jax))
    grad_mid_exact = float(
        jax.grad(lambda e: _advection_diffusion_exact(0.5, e, jnp))(eps_jax)
    )
    np.testing.assert_allclose(grad_mid_jax, grad_mid_exact, rtol=1e-10, atol=1e-10)


def test_yaml_dsl_loads_solves_and_differentiates() -> None:
    """Load Exploring ODEs advection-diffusion BVP from YAML and verify NumPy + JAX + jax.grad."""
    yaml_path = Path(__file__).resolve().parents[1] / "examples" / "advection_diffusion.yaml"
    prob = load_ode_yaml(yaml_path)

    sol_np = SpectralSolve(prob, backend="numpy")
    sol_jax = SpectralSolve(prob, backend="jax", n=65)
    xx = np.linspace(0.0, 1.0, 31).reshape((-1, 1))
    np.testing.assert_allclose(np.asarray(sol_jax(xx)), sol_np(xx), rtol=1e-12, atol=1e-12)

    # Override YAML parameter with a JAX tracer for autodiff
    def yaml_integral(eps_param: jax.Array) -> jax.Array:
        p = load_ode_yaml(yaml_path, params={"eps": eps_param})
        return jnp.asarray(SpectralSolve(p, backend="jax", n=65).integral())

    eps_jax = jnp.asarray(0.08, dtype=jnp.float64)
    g_yaml = float(jax.grad(yaml_integral)(eps_jax))
    g_exact = float(jax.grad(lambda e: _advection_diffusion_exact_integral(e, jnp))(eps_jax))
    np.testing.assert_allclose(g_yaml, g_exact, rtol=1e-10, atol=1e-10)


def test_harmonic_oscillator_bvp_and_neumann_bc_both_backends() -> None:
    """Verify ``u'' + omega^2 u = 0`` with jax.grad w.r.t. omega, and Neumann BCs."""
    dom = Domain(0.0, 1.0)

    def oscillator_integral(omega: Any) -> Any:
        prob = ODEProblem(
            domain=dom,
            operator=(D(dom) ** 2) + (omega**2),
            rhs=0.0,
            bcs=(
                BoundaryCondition.dirichlet("left", 0.0),
                BoundaryCondition.dirichlet("right", 1.0),
            ),
            name="harmonic_oscillator",
        )
        return SpectralSolve(prob, backend="jax", n=33).integral()

    # Exact: u(x) = sin(w*x)/sin(w), integral = (1 - cos(w)) / (w * sin(w)) = tan(w/2)/w
    w0 = jnp.asarray(2.0, dtype=jnp.float64)

    def exact_osc_int(w: jax.Array) -> jax.Array:
        return (1.0 - jnp.cos(w)) / (w * jnp.sin(w))

    np.testing.assert_allclose(float(oscillator_integral(w0)), float(exact_osc_int(w0)), rtol=1e-12)
    np.testing.assert_allclose(
        float(jax.grad(oscillator_integral)(w0)),
        float(jax.grad(exact_osc_int)(w0)),
        rtol=1e-11,
    )

    # Neumann BC test: u'' - u = 0, u'(0) = 0, u(1) = cosh(1) => u(x) = cosh(x)
    neumann_prob = ODEProblem(
        domain=dom,
        operator=(D(dom) ** 2) - 1.0,
        rhs=0.0,
        bcs=(
            BoundaryCondition.neumann("left", 0.0),
            BoundaryCondition.dirichlet("right", float(np.cosh(1.0))),
        ),
        name="cosh_neumann",
    )
    xx = np.linspace(0.0, 1.0, 21).reshape((-1, 1))
    sol_np = SpectralSolve(neumann_prob, backend="numpy")
    sol_jax = SpectralSolve(neumann_prob, backend="jax", n=33)
    np.testing.assert_allclose(sol_np(xx), np.cosh(xx), rtol=1e-12, atol=1e-12)
    np.testing.assert_allclose(np.asarray(sol_jax(xx)), np.cosh(xx), rtol=1e-12, atol=1e-12)

    # Declarative ChebFun lifting check
    cf = ChebFun(lambda x: np.sin(x), Domain(0.0, np.pi)).to_numpy_chebfun()
    np.testing.assert_allclose(cf.sum(), [[2.0]], rtol=1e-13, atol=1e-13)
