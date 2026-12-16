"""Lifting and spectral collocation solver mapping the External DSL to NumPy and JAX."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Literal

import numpy as np
from numpy.typing import NDArray

import matlab_runtime_numpy as ml
from chebfun_dsl.ast_nodes import BoundaryCondition, Domain, ODEProblem
from chebfun_dsl.yaml_loader import _eval_coeff_at_nodes
from chebfun_target import Chebfun, chebtech, chebtech2, chebtech2_from_coeffs, standardChop


def _diffmat_numpy(n: int, order: int, domain: Domain) -> NDArray[np.float64]:
    """Chebyshev collocation differentiation matrix on *domain* using translated ``chebpts``."""
    if order == 0:
        return np.eye(n, dtype=np.float64)
    if n <= 1:
        return np.zeros((n, n), dtype=np.float64)

    x = np.asarray(chebtech2.chebpts(n), dtype=np.float64).reshape(-1)
    c = np.ones(n, dtype=np.float64)
    c[0] = 2.0
    c[-1] = 2.0
    c *= (-1.0) ** np.arange(n, dtype=np.float64)

    dx = x[:, None] - x[None, :]
    d1 = (c[:, None] / c[None, :]) / (dx + np.eye(n, dtype=np.float64))
    d1 -= np.diag(np.sum(d1, axis=1))
    d1 *= 2.0 / domain.length

    if order == 1:
        return np.asarray(d1, dtype=np.float64)
    out = d1
    for _ in range(order - 1):
        out = out @ d1
    return np.asarray(out, dtype=np.float64)


def _bc_row_index(bc: BoundaryCondition, n: int, domain: Domain) -> int:
    if bc.at == "left":
        return 0
    if bc.at == "right":
        return n - 1
    pos = float(bc.at)
    if abs(pos - domain.a) <= 1e-12:
        return 0
    if abs(pos - domain.b) <= 1e-12:
        return n - 1
    msg = f"Boundary condition point {bc.at!r} must match domain endpoints {domain.bounds}"
    raise ValueError(msg)


@dataclass(frozen=True, slots=True)
class SpectralSolution:
    """Backend-agnostic solution returned by ``SpectralSolve``."""

    domain: Domain
    backend: Literal["numpy", "jax"]
    n: int
    nodes: Any
    values: Any
    coeffs: Any
    chebfun: Chebfun | None = None

    def _to_unit(self, x: Any) -> Any:
        a, b = self.domain.bounds
        return (2.0 * x - (a + b)) / (b - a)

    def eval(self, x: Any) -> Any:
        """Evaluate the spectral solution at point(s) *x* in ``[a, b]``."""
        if self.backend == "numpy":
            if self.chebfun is not None:
                return self.chebfun(x)
            return chebtech.clenshaw(self._to_unit(ml.ml_array(x)), self.coeffs)

        import jax.numpy as jnp

        from matlab_backends import jax_runtime as jl

        x_arr = jl.jl_array(jnp.asarray(x, dtype=jnp.float64))
        t = self._to_unit(x_arr)
        return jl.clenshaw_jax(t, self.coeffs)

    def __call__(self, x: Any) -> Any:
        return self.eval(x)

    def integral(self) -> Any:
        """Return the definite integral over ``domain`` (scalar array on NumPy or JAX scalar)."""
        if self.backend == "numpy":
            if self.chebfun is not None:
                return float(ml.ml_scalar(self.chebfun.sum()))
            w = chebtech2.quadwts(self.n) * (0.5 * self.domain.length)
            return float(ml.ml_scalar(w @ self.values))

        from matlab_backends import jax_runtime as jl

        w_jax = jl.quadwts_jax(self.n, self.domain.bounds)
        return (w_jax @ self.values)[0, 0]

    def sum(self) -> Any:
        return self.integral()


def _solve_numpy_fixed(problem: ODEProblem, n: int) -> SpectralSolution:
    domain = problem.domain
    a, b = domain.bounds
    t_unit = np.asarray(chebtech2.chebpts(n), dtype=np.float64)
    x_phys = 0.5 * (b - a) * t_unit + 0.5 * (a + b)

    # Assemble linear differential operator matrix L
    op_mat = np.zeros((n, n), dtype=np.float64)
    d_cache: dict[int, NDArray[np.float64]] = {}
    for term in problem.operator.terms:
        if term.order not in d_cache:
            d_cache[term.order] = _diffmat_numpy(n, term.order, domain)
        c_vec = _eval_coeff_at_nodes(term.coeff, x_phys, np).reshape(-1)
        op_mat += c_vec[:, None] * d_cache[term.order]

    rhs_vec = _eval_coeff_at_nodes(problem.rhs, x_phys, np).reshape((n, 1))

    # Enforce boundary conditions via spectral boundary bordering
    d1 = d_cache.get(1)
    for bc in problem.bcs:
        row_idx = _bc_row_index(bc, n, domain)
        bc_row = np.zeros(n, dtype=np.float64)
        if bc.kind == "dirichlet":
            bc_row[row_idx] = 1.0
        elif bc.kind == "neumann":
            if d1 is None:
                d1 = _diffmat_numpy(n, 1, domain)
            bc_row = d1[row_idx, :].copy()
        else:
            if d1 is None:
                d1 = _diffmat_numpy(n, 1, domain)
            bc_row = float(bc.beta) * d1[row_idx, :]
            bc_row[row_idx] += float(bc.alpha)
        op_mat[row_idx, :] = bc_row
        rhs_vec[row_idx, 0] = float(bc.value)

    u_vals = np.asarray(ml.linsolve(op_mat, rhs_vec), dtype=np.float64)
    coeffs = np.asarray(chebtech2.vals2coeffs(u_vals), dtype=np.float64)
    cf = Chebfun(domain=domain.bounds, tech=chebtech2_from_coeffs(coeffs))
    return SpectralSolution(
        domain=domain,
        backend="numpy",
        n=n,
        nodes=x_phys,
        values=u_vals,
        coeffs=coeffs,
        chebfun=cf,
    )


def _solve_numpy(problem: ODEProblem, n: int | None, tol: float) -> SpectralSolution:
    if n is not None:
        return _solve_numpy_fixed(problem, n)

    # Adaptive host-side degree doubling guided by translated standardChop
    size_n = 17
    sol = _solve_numpy_fixed(problem, size_n)
    while size_n <= 1025:
        sol = _solve_numpy_fixed(problem, size_n)
        cutoff = ml.ml_int(standardChop(sol.coeffs, tol))
        if cutoff < size_n:
            return sol
        size_n = 2 * (size_n - 1) + 1
    return sol


def _solve_jax(problem: ODEProblem, n: int) -> SpectralSolution:
    import jax.numpy as jnp

    from matlab_backends import jax_runtime as jl

    domain = problem.domain
    x_phys = jl.chebpts_jax(n, domain.bounds)

    op_mat = jnp.zeros((n, n), dtype=jnp.float64)
    d_cache: dict[int, Any] = {}
    for term in problem.operator.terms:
        if term.order not in d_cache:
            d_cache[term.order] = jl.diffmat_jax(n, term.order, domain.bounds)
        c_vec = _eval_coeff_at_nodes(term.coeff, x_phys, jnp).reshape(-1)
        op_mat = op_mat + c_vec[:, None] * d_cache[term.order]

    rhs_vec = _eval_coeff_at_nodes(problem.rhs, x_phys, jnp).reshape((n, 1))

    d1 = d_cache.get(1)
    for bc in problem.bcs:
        row_idx = _bc_row_index(bc, n, domain)
        if bc.kind == "dirichlet":
            bc_row = jnp.zeros(n, dtype=jnp.float64).at[row_idx].set(1.0)
        elif bc.kind == "neumann":
            if d1 is None:
                d1 = jl.diffmat_jax(n, 1, domain.bounds)
            bc_row = d1[row_idx, :]
        else:
            if d1 is None:
                d1 = jl.diffmat_jax(n, 1, domain.bounds)
            bc_row = bc.beta * d1[row_idx, :]
            bc_row = bc_row.at[row_idx].add(bc.alpha)
        op_mat = op_mat.at[row_idx, :].set(bc_row)
        rhs_vec = rhs_vec.at[row_idx, 0].set(bc.value)

    u_vals = jnp.linalg.solve(op_mat, rhs_vec)
    coeffs = jl.vals2coeffs_jax(u_vals)
    return SpectralSolution(
        domain=domain,
        backend="jax",
        n=n,
        nodes=x_phys,
        values=u_vals,
        coeffs=coeffs,
        chebfun=None,
    )


def SpectralSolve(
    problem: ODEProblem,
    *,
    backend: Literal["numpy", "jax"] = "numpy",
    n: int | None = None,
    tol: float = 1e-13,
) -> SpectralSolution:
    """Solve a declarative ``ODEProblem`` via Chebyshev spectral collocation.

    - ``backend="numpy"`` lifts onto the Phase 4 translated Chebfun kernels
      (adaptive degree doubling via ``standardChop`` when ``n=None``).
    - ``backend="jax"`` executes a pure-JAX fixed-degree spectral solve
      (default ``n=65``) differentiable end-to-end with ``jax.grad``.
    """
    if backend == "numpy":
        return _solve_numpy(problem, n=n, tol=tol)
    if backend == "jax":
        return _solve_jax(problem, n=65 if n is None else int(n))
    msg = f"Unsupported SpectralSolve backend: {backend!r} (expected 'numpy' or 'jax')"
    raise ValueError(msg)
