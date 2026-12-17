"""Lifting and spectral collocation/ultraspherical solvers mapping the DSL to NumPy and JAX."""

from __future__ import annotations

import inspect
from collections.abc import Callable
from dataclasses import dataclass
from typing import Any, Literal, overload

import numpy as np
import scipy.linalg
from numpy.typing import NDArray

import matlab_runtime_numpy as ml
from chebfun_dsl.ast_nodes import (
    BoundaryCondition,
    DiffOp,
    Domain,
    EigenvalueProblem,
    NonlinearODEProblem,
    ODEProblem,
)
from chebfun_dsl.yaml_loader import _eval_coeff_at_nodes
from chebfun_target import Chebfun, chebtech, chebtech2, chebtech2_from_coeffs, standardChop
from matlab_runtime_numpy.array_api_compat import (
    chebpts_xp,
    clenshaw_xp,
    diffmat_xp,
    quadwts_xp,
    ultraspherical_bvp_solve_xp,
    vals2coeffs_xp,
)


def _diffmat_numpy(n: int, order: int, domain: Domain) -> NDArray[np.float64]:
    """Chebyshev collocation differentiation matrix on *domain* via shared Array-API kernel."""
    return np.asarray(diffmat_xp(n, order, domain.bounds, xp=np), dtype=np.float64)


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


def _call_nonlinear_residual(
    fn: Callable[..., Any],
    x: Any,
    u: Any,
    du: Any,
    d2u: Any,
    xp: Any,
) -> Any:
    try:
        params = [
            p
            for p in inspect.signature(fn).parameters.values()
            if p.kind
            in (inspect.Parameter.POSITIONAL_ONLY, inspect.Parameter.POSITIONAL_OR_KEYWORD)
        ]
        nargs = len(params)
    except (TypeError, ValueError):
        nargs = 5
    if nargs >= 5:
        return fn(x, u, du, d2u, xp)
    if nargs == 4:
        return fn(x, u, du, d2u)
    if nargs == 3:
        return fn(x, u, du)
    return fn(u)


@dataclass(frozen=True, slots=True)
class SpectralSolution:
    """Backend-agnostic BVP solution returned by ``SpectralSolve``."""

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
        return clenshaw_xp(t, self.coeffs, xp=jnp)

    def __call__(self, x: Any) -> Any:
        return self.eval(x)

    def integral(self) -> Any:
        """Return the definite integral over ``domain`` (scalar float on NumPy or JAX scalar)."""
        if self.backend == "numpy":
            if self.chebfun is not None:
                return float(ml.ml_scalar(self.chebfun.sum()))
            w = quadwts_xp(self.n, self.domain.bounds, xp=np)
            return float(ml.ml_scalar(w @ self.values))

        import jax.numpy as jnp

        w_jax = quadwts_xp(self.n, self.domain.bounds, xp=jnp)
        return (w_jax @ self.values)[0, 0]

    def sum(self) -> Any:
        return self.integral()


@dataclass(frozen=True, slots=True)
class EigenvalueSolution:
    """Backend-agnostic differential eigenvalue solution returned by ``SpectralSolve``."""

    domain: Domain
    backend: Literal["numpy", "jax"]
    n: int
    nodes: Any
    eigenvalues: Any
    eigenvectors: Any
    eigenfunctions: tuple[Chebfun, ...] = ()


# ---------------------------------------------------------------------------
# Linear BVP solvers (Collocation & Ultraspherical)
# ---------------------------------------------------------------------------


def _assemble_linear_op_np(
    op: DiffOp,
    x_phys: NDArray[np.float64],
    n: int,
    domain: Domain,
    d_cache: dict[int, NDArray[np.float64]],
) -> NDArray[np.float64]:
    op_mat = np.zeros((n, n), dtype=np.float64)
    for term in op.terms:
        if term.order not in d_cache:
            d_cache[term.order] = _diffmat_numpy(n, term.order, domain)
        c_vec = _eval_coeff_at_nodes(term.coeff, x_phys, np).reshape(-1)
        op_mat += c_vec[:, None] * d_cache[term.order]
    return op_mat


def _assemble_linear_op_jax(
    op: DiffOp,
    x_phys: Any,
    n: int,
    domain: Domain,
    d_cache: dict[int, Any],
    jnp: Any,
) -> Any:
    op_mat = jnp.zeros((n, n), dtype=jnp.float64)
    for term in op.terms:
        if term.order not in d_cache:
            d_cache[term.order] = diffmat_xp(n, term.order, domain.bounds, xp=jnp)
        c_vec = _eval_coeff_at_nodes(term.coeff, x_phys, jnp).reshape(-1)
        op_mat = op_mat + c_vec[:, None] * d_cache[term.order]
    return op_mat


def _solve_numpy_fixed(
    problem: ODEProblem,
    n: int,
    *,
    method: Literal["collocation", "ultraspherical"] = "collocation",
) -> SpectralSolution:
    domain = problem.domain
    x_phys = np.asarray(chebpts_xp(n, domain.bounds, xp=np), dtype=np.float64)

    if method == "ultraspherical":
        terms_t: list[tuple[int, Any]] = []
        for term in problem.operator.terms:
            if callable(term.coeff):
                c_vals = _eval_coeff_at_nodes(term.coeff, x_phys, np).reshape((n, 1))
                terms_t.append((term.order, vals2coeffs_xp(c_vals, xp=np).reshape(-1)))
            else:
                terms_t.append((term.order, float(term.coeff)))
        rhs_vals = _eval_coeff_at_nodes(problem.rhs, x_phys, np).reshape((n, 1))
        rhs_t = vals2coeffs_xp(rhs_vals, xp=np).reshape(-1)
        bc_tuples = tuple(
            (
                "left" if _bc_row_index(bc, n, domain) == 0 else "right",
                bc.kind,
                float(bc.value),
                float(bc.alpha),
                float(bc.beta),
            )
            for bc in problem.bcs
        )
        coeffs = np.asarray(
            ultraspherical_bvp_solve_xp(terms_t, rhs_t, bc_tuples, n, domain.bounds, xp=np),
            dtype=np.float64,
        )
        u_vals = np.asarray(chebtech2.coeffs2vals(coeffs), dtype=np.float64)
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

    d_cache: dict[int, NDArray[np.float64]] = {}
    op_mat = _assemble_linear_op_np(problem.operator, x_phys, n, domain, d_cache)
    rhs_vec = _eval_coeff_at_nodes(problem.rhs, x_phys, np).reshape((n, 1))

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
    coeffs = np.asarray(vals2coeffs_xp(u_vals, xp=np), dtype=np.float64)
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


def _solve_numpy(
    problem: ODEProblem,
    n: int | None,
    tol: float,
    *,
    method: Literal["collocation", "ultraspherical"] = "collocation",
) -> SpectralSolution:
    if n is not None:
        return _solve_numpy_fixed(problem, n, method=method)

    size_n = 17
    sol = _solve_numpy_fixed(problem, size_n, method=method)
    while size_n <= 1025:
        sol = _solve_numpy_fixed(problem, size_n, method=method)
        cutoff = ml.ml_int(standardChop(sol.coeffs, tol))
        if cutoff < size_n:
            return sol
        size_n = 2 * (size_n - 1) + 1
    return sol


def _ensure_jax_x64() -> Any:
    """Import ``jax`` and ensure IEEE 754 float64 precision is enabled for spectral solves."""
    import jax
    import jax.numpy as jnp

    jax.config.update("jax_enable_x64", True)  # type: ignore[no-untyped-call]
    return jnp


def _solve_jax(
    problem: ODEProblem,
    n: int,
    *,
    method: Literal["collocation", "ultraspherical"] = "collocation",
) -> SpectralSolution:
    jnp = _ensure_jax_x64()

    domain = problem.domain
    x_phys = chebpts_xp(n, domain.bounds, xp=jnp)

    if method == "ultraspherical":
        terms_t: list[tuple[int, Any]] = []
        for term in problem.operator.terms:
            if callable(term.coeff):
                c_vals = _eval_coeff_at_nodes(term.coeff, x_phys, jnp).reshape((n, 1))
                terms_t.append((term.order, vals2coeffs_xp(c_vals, xp=jnp).reshape(-1)))
            else:
                terms_t.append((term.order, term.coeff))
        rhs_vals = _eval_coeff_at_nodes(problem.rhs, x_phys, jnp).reshape((n, 1))
        rhs_t = vals2coeffs_xp(rhs_vals, xp=jnp).reshape(-1)
        bc_tuples = tuple(
            (
                "left" if _bc_row_index(bc, n, domain) == 0 else "right",
                bc.kind,
                bc.value,
                bc.alpha,
                bc.beta,
            )
            for bc in problem.bcs
        )
        coeffs = ultraspherical_bvp_solve_xp(
            terms_t, rhs_t, bc_tuples, n, domain.bounds, xp=jnp
        )
        from matlab_backends import jax_runtime as jl

        u_vals = jl.coeffs2vals_jax(coeffs)
        return SpectralSolution(
            domain=domain,
            backend="jax",
            n=n,
            nodes=x_phys,
            values=u_vals,
            coeffs=coeffs,
            chebfun=None,
        )

    d_cache: dict[int, Any] = {}
    op_mat = _assemble_linear_op_jax(problem.operator, x_phys, n, domain, d_cache, jnp)
    rhs_vec = _eval_coeff_at_nodes(problem.rhs, x_phys, jnp).reshape((n, 1))

    d1 = d_cache.get(1)
    for bc in problem.bcs:
        row_idx = _bc_row_index(bc, n, domain)
        if bc.kind == "dirichlet":
            bc_row = jnp.zeros(n, dtype=jnp.float64).at[row_idx].set(1.0)
        elif bc.kind == "neumann":
            if d1 is None:
                d1 = diffmat_xp(n, 1, domain.bounds, xp=jnp)
            bc_row = d1[row_idx, :]
        else:
            if d1 is None:
                d1 = diffmat_xp(n, 1, domain.bounds, xp=jnp)
            bc_row = bc.beta * d1[row_idx, :]
            bc_row = bc_row.at[row_idx].add(bc.alpha)
        op_mat = op_mat.at[row_idx, :].set(bc_row)
        rhs_vec = rhs_vec.at[row_idx, 0].set(bc.value)

    u_vals = jnp.linalg.solve(op_mat, rhs_vec)
    coeffs = vals2coeffs_xp(u_vals, xp=jnp)
    return SpectralSolution(
        domain=domain,
        backend="jax",
        n=n,
        nodes=x_phys,
        values=u_vals,
        coeffs=coeffs,
        chebfun=None,
    )


# ---------------------------------------------------------------------------
# Nonlinear BVP solvers (Damped Newton on NumPy & Differentiable Newton on JAX)
# ---------------------------------------------------------------------------


def _solve_nonlinear_numpy_fixed(
    problem: NonlinearODEProblem,
    n: int,
    *,
    init_vals: NDArray[np.float64] | None = None,
    max_iter: int = 30,
) -> SpectralSolution:
    domain = problem.domain
    x_phys = np.asarray(chebpts_xp(n, domain.bounds, xp=np), dtype=np.float64)
    x_1d = x_phys.reshape(-1)
    d1 = _diffmat_numpy(n, 1, domain)
    d2 = _diffmat_numpy(n, 2, domain)

    if init_vals is not None:
        u = init_vals.reshape(-1).copy()
    else:
        u = _eval_coeff_at_nodes(problem.init, x_phys, np).reshape(-1).copy()

    def _residual(u_vec: NDArray[np.float64]) -> NDArray[np.float64]:
        du = d1 @ u_vec
        d2u = d2 @ u_vec
        res = np.asarray(
            _call_nonlinear_residual(problem.residual, x_1d, u_vec, du, d2u, np),
            dtype=np.float64,
        ).reshape(-1).copy()
        for bc in problem.bcs:
            row_idx = _bc_row_index(bc, n, domain)
            if bc.kind == "dirichlet":
                res[row_idx] = u_vec[row_idx] - float(bc.value)
            elif bc.kind == "neumann":
                res[row_idx] = du[row_idx] - float(bc.value)
            else:
                res[row_idx] = (
                    float(bc.alpha) * u_vec[row_idx]
                    + float(bc.beta) * du[row_idx]
                    - float(bc.value)
                )
        return res

    r = _residual(u)
    for _ in range(max_iter):
        norm_r = float(np.linalg.norm(r, ord=np.inf))
        if norm_r <= 1e-12:
            break
        jac = np.zeros((n, n), dtype=np.float64)
        eps_fd = 1e-7
        for j in range(n):
            h = eps_fd * max(1.0, abs(float(u[j])))
            u_p = u.copy()
            u_p[j] += h
            jac[:, j] = (_residual(u_p) - r) / h
        step = np.linalg.solve(jac, -r)
        step_norm = float(np.linalg.norm(step, ord=np.inf))

        alpha = 1.0
        best_u = u + step
        best_r = _residual(best_u)
        best_norm = float(np.linalg.norm(best_r, ord=np.inf))
        while best_norm > (1.0 - 1e-4 * alpha) * norm_r and alpha > 1e-4:
            alpha *= 0.5
            cand_u = u + alpha * step
            cand_r = _residual(cand_u)
            cand_norm = float(np.linalg.norm(cand_r, ord=np.inf))
            if cand_norm < best_norm:
                best_u, best_r, best_norm = cand_u, cand_r, cand_norm
        u, r = best_u, best_r
        if step_norm <= 1e-12 * max(1.0, float(np.linalg.norm(u, ord=np.inf))):
            break

    u_col = u.reshape((n, 1))
    coeffs = np.asarray(vals2coeffs_xp(u_col, xp=np), dtype=np.float64)
    cf = Chebfun(domain=domain.bounds, tech=chebtech2_from_coeffs(coeffs))
    return SpectralSolution(
        domain=domain,
        backend="numpy",
        n=n,
        nodes=x_phys,
        values=u_col,
        coeffs=coeffs,
        chebfun=cf,
    )


def _solve_nonlinear_numpy(
    problem: NonlinearODEProblem, n: int | None, tol: float
) -> SpectralSolution:
    if n is not None:
        return _solve_nonlinear_numpy_fixed(problem, n)

    size_n = 17
    sol = _solve_nonlinear_numpy_fixed(problem, size_n)
    while size_n <= 257:
        cutoff = ml.ml_int(standardChop(sol.coeffs, tol))
        if cutoff < size_n:
            return sol
        next_n = 2 * (size_n - 1) + 1
        x_next = np.asarray(chebpts_xp(next_n, problem.domain.bounds, xp=np), dtype=np.float64)
        init_next = np.asarray(sol(x_next), dtype=np.float64)
        size_n = next_n
        sol = _solve_nonlinear_numpy_fixed(problem, size_n, init_vals=init_next)
    return sol


def _solve_nonlinear_jax(
    problem: NonlinearODEProblem, n: int, *, max_iter: int = 12
) -> SpectralSolution:
    """Pure-JAX fixed-degree Newton solver using ``jax.jacfwd`` + ``jax.lax.scan``.

    End-to-end differentiable with ``jax.grad`` and ``jax.jit`` with respect to
    ODE parameters entering ``problem.residual`` or ``problem.bcs``.
    """
    import jax

    jnp = _ensure_jax_x64()

    domain = problem.domain
    x_phys = chebpts_xp(n, domain.bounds, xp=jnp)
    x_1d = x_phys.reshape(-1)
    d1 = diffmat_xp(n, 1, domain.bounds, xp=jnp)
    d2 = diffmat_xp(n, 2, domain.bounds, xp=jnp)

    u0 = _eval_coeff_at_nodes(problem.init, x_phys, jnp).reshape(-1)

    def _residual(u_vec: Any) -> Any:
        du = d1 @ u_vec
        d2u = d2 @ u_vec
        res = jnp.asarray(
            _call_nonlinear_residual(problem.residual, x_1d, u_vec, du, d2u, jnp),
            dtype=jnp.float64,
        ).reshape(-1)
        for bc in problem.bcs:
            row_idx = _bc_row_index(bc, n, domain)
            if bc.kind == "dirichlet":
                bc_val = u_vec[row_idx] - bc.value
            elif bc.kind == "neumann":
                bc_val = du[row_idx] - bc.value
            else:
                bc_val = bc.alpha * u_vec[row_idx] + bc.beta * du[row_idx] - bc.value
            res = res.at[row_idx].set(bc_val)
        return res

    jac_fn = jax.jacfwd(_residual)

    def _newton_step(u_curr: Any, _step_idx: Any) -> tuple[Any, None]:
        r = _residual(u_curr)
        norm_r = jnp.max(jnp.abs(r))
        jac = jac_fn(u_curr)
        delta = jnp.linalg.solve(jac, -r)
        # Mild backtracking check (alpha in {1.0, 0.5, 0.25}) staying 100% branchless
        r_full = _residual(u_curr + delta)
        r_half = _residual(u_curr + 0.5 * delta)
        n_full = jnp.max(jnp.abs(r_full))
        n_half = jnp.max(jnp.abs(r_half))
        chosen = jnp.where(n_full <= n_half, delta, 0.5 * delta)
        u_next = jnp.where(norm_r > 1e-13, u_curr + chosen, u_curr)
        return (u_next, None)

    u_sol, _ = jax.lax.scan(_newton_step, u0, jnp.arange(max_iter))
    u_col = u_sol.reshape((n, 1))
    coeffs = vals2coeffs_xp(u_col, xp=jnp)
    return SpectralSolution(
        domain=domain,
        backend="jax",
        n=n,
        nodes=x_phys,
        values=u_col,
        coeffs=coeffs,
        chebfun=None,
    )


# ---------------------------------------------------------------------------
# Differential eigenvalue solvers (Boundary-eliminated on NumPy & JAX)
# ---------------------------------------------------------------------------


def _solve_eigenvalue_numpy(problem: EigenvalueProblem, n: int) -> EigenvalueSolution:
    domain = problem.domain
    x_phys = np.asarray(chebpts_xp(n, domain.bounds, xp=np), dtype=np.float64)
    d_cache: dict[int, NDArray[np.float64]] = {}
    l_mat = _assemble_linear_op_np(problem.operator, x_phys, n, domain, d_cache)
    if problem.rhs_operator is not None:
        m_mat = _assemble_linear_op_np(problem.rhs_operator, x_phys, n, domain, d_cache)
    else:
        m_mat = np.eye(n, dtype=np.float64)

    d1 = d_cache.get(1)
    bc_indices: list[int] = []
    bc_rows_list: list[NDArray[np.float64]] = []
    for bc in problem.bcs:
        row_idx = _bc_row_index(bc, n, domain)
        bc_indices.append(row_idx)
        row = np.zeros(n, dtype=np.float64)
        if bc.kind == "dirichlet":
            row[row_idx] = 1.0
        elif bc.kind == "neumann":
            if d1 is None:
                d1 = _diffmat_numpy(n, 1, domain)
            row = d1[row_idx, :].copy()
        else:
            if d1 is None:
                d1 = _diffmat_numpy(n, 1, domain)
            row = float(bc.beta) * d1[row_idx, :]
            row[row_idx] += float(bc.alpha)
        bc_rows_list.append(row)

    int_indices = [i for i in range(n) if i not in bc_indices]
    if bc_indices:
        b_mat = np.vstack(bc_rows_list)
        b_bc = b_mat[:, bc_indices]
        b_int = b_mat[:, int_indices]
        elim = -np.linalg.solve(b_bc, b_int)  # u_bc = elim @ u_int
        l_red = (
            l_mat[np.ix_(int_indices, int_indices)]
            + l_mat[np.ix_(int_indices, bc_indices)] @ elim
        )
        m_red = (
            m_mat[np.ix_(int_indices, int_indices)]
            + m_mat[np.ix_(int_indices, bc_indices)] @ elim
        )
    else:
        elim = np.zeros((0, n), dtype=np.float64)
        l_red = l_mat
        m_red = m_mat

    eigvals, eigvecs_int = scipy.linalg.eig(l_red, m_red)
    finite_mask = np.isfinite(eigvals)
    vals = eigvals[finite_mask]
    vecs_int = eigvecs_int[:, finite_mask]

    if problem.which == "SM":
        order = np.argsort(np.abs(vals))
    elif problem.which == "SR":
        order = np.argsort(np.real(vals))
    else:
        order = np.argsort(-np.real(vals))

    k_take = min(problem.k, vals.size)
    sel_vals = vals[order[:k_take]]
    sel_vecs_int = vecs_int[:, order[:k_take]]
    if np.max(np.abs(np.imag(sel_vals))) < 1e-10:
        sel_vals = np.real(sel_vals)
        sel_vecs_int = np.real(sel_vecs_int)

    quad_w = np.asarray(quadwts_xp(n, domain.bounds, xp=np), dtype=np.float64)
    full_vecs = np.zeros((n, k_take), dtype=sel_vecs_int.dtype)
    efuns: list[Chebfun] = []
    for j in range(k_take):
        v_full = np.zeros((n,), dtype=sel_vecs_int.dtype)
        v_full[int_indices] = sel_vecs_int[:, j]
        if bc_indices:
            v_full[bc_indices] = elim @ sel_vecs_int[:, j]
        v_real = np.real(v_full).reshape((n, 1))
        l2 = float(np.sqrt(max(float((quad_w @ (v_real * v_real))[0, 0]), 1e-30)))
        v_real = v_real / l2
        if float(v_real[np.argmax(np.abs(v_real)), 0]) < 0.0:
            v_real = -v_real
        full_vecs[:, j] = v_real.reshape(-1)
        c = np.asarray(vals2coeffs_xp(v_real, xp=np), dtype=np.float64)
        efuns.append(Chebfun(domain=domain.bounds, tech=chebtech2_from_coeffs(c)))

    return EigenvalueSolution(
        domain=domain,
        backend="numpy",
        n=n,
        nodes=x_phys,
        eigenvalues=sel_vals,
        eigenvectors=full_vecs,
        eigenfunctions=tuple(efuns),
    )


def _make_jax_eigvals_vjp(k: int, which: Literal["SM", "SR", "LR"]) -> Callable[[Any], Any]:
    """Build a ``jax.custom_vjp`` eigenvalue extractor using exact biorthogonal perturbation.

    For simple eigenvalues ``A V = V diag(lam)``, ``d(lam_j)/dA = (V^{-1})_{j,:}^T V_{:,j}^T``
    (Hellmann-Feynman / biorthogonal adjoint), giving exact ``jax.grad`` through non-symmetric
    Chebyshev spectral differentiation matrices.
    """
    import jax
    import jax.numpy as jnp

    def _select_indices(w: Any) -> Any:
        if which == "SM":
            return jnp.argsort(jnp.abs(w))[:k]
        if which == "SR":
            return jnp.argsort(jnp.real(w))[:k]
        return jnp.argsort(-jnp.real(w))[:k]

    @jax.custom_vjp
    def _eigvals_sorted(a_mat: Any) -> Any:
        w, _ = jnp.linalg.eig(a_mat)
        idx = _select_indices(w)
        return jnp.real(w[idx])

    def _fwd(a_mat: Any) -> tuple[Any, tuple[Any, Any]]:
        w, v = jnp.linalg.eig(a_mat)
        idx = _select_indices(w)
        v_inv = jnp.linalg.inv(v)
        return jnp.real(w[idx]), (v[:, idx], v_inv[idx, :])

    def _bwd(res: tuple[Any, Any], g_vals: Any) -> tuple[Any]:
        v_sel, v_inv_sel = res
        # dL/dA_{p,q} = sum_j g_j * (V^{-1})_{j, p} * V_{q, j}
        grad_a = jnp.real((v_inv_sel.T * g_vals[None, :]) @ v_sel.T)
        return (grad_a,)

    _eigvals_sorted.defvjp(_fwd, _bwd)
    return _eigvals_sorted


def _solve_eigenvalue_jax(problem: EigenvalueProblem, n: int) -> EigenvalueSolution:
    import jax

    jnp = _ensure_jax_x64()

    domain = problem.domain
    x_phys = chebpts_xp(n, domain.bounds, xp=jnp)
    d_cache: dict[int, Any] = {}
    l_mat = _assemble_linear_op_jax(problem.operator, x_phys, n, domain, d_cache, jnp)
    if problem.rhs_operator is not None:
        m_mat = _assemble_linear_op_jax(problem.rhs_operator, x_phys, n, domain, d_cache, jnp)
    else:
        m_mat = jnp.eye(n, dtype=jnp.float64)

    d1 = d_cache.get(1)
    bc_indices: list[int] = []
    bc_rows_list: list[Any] = []
    for bc in problem.bcs:
        row_idx = _bc_row_index(bc, n, domain)
        bc_indices.append(row_idx)
        if bc.kind == "dirichlet":
            row = jnp.zeros(n, dtype=jnp.float64).at[row_idx].set(1.0)
        elif bc.kind == "neumann":
            if d1 is None:
                d1 = diffmat_xp(n, 1, domain.bounds, xp=jnp)
            row = d1[row_idx, :]
        else:
            if d1 is None:
                d1 = diffmat_xp(n, 1, domain.bounds, xp=jnp)
            row = bc.beta * d1[row_idx, :]
            row = row.at[row_idx].add(bc.alpha)
        bc_rows_list.append(row)

    int_indices = [i for i in range(n) if i not in bc_indices]
    int_idx_arr = jnp.asarray(int_indices, dtype=jnp.int32)
    if bc_indices:
        bc_idx_arr = jnp.asarray(bc_indices, dtype=jnp.int32)
        b_mat = jnp.stack(bc_rows_list, axis=0)
        b_bc = b_mat[:, bc_idx_arr]
        b_int = b_mat[:, int_idx_arr]
        elim = -jnp.linalg.solve(b_bc, b_int)
        l_red = (
            l_mat[jnp.ix_(int_idx_arr, int_idx_arr)]
            + l_mat[jnp.ix_(int_idx_arr, bc_idx_arr)] @ elim
        )
        m_red = (
            m_mat[jnp.ix_(int_idx_arr, int_idx_arr)]
            + m_mat[jnp.ix_(int_idx_arr, bc_idx_arr)] @ elim
        )
    else:
        elim = jnp.zeros((0, n), dtype=jnp.float64)
        l_red = l_mat
        m_red = m_mat

    a_std = jnp.linalg.solve(m_red, l_red) if problem.rhs_operator is not None else l_red
    k_take = min(problem.k, a_std.shape[0])
    eigvals_fn = _make_jax_eigvals_vjp(k_take, problem.which)
    sel_vals = eigvals_fn(a_std)

    # Compute eigenvectors under stop_gradient so eigenvalue jax.grad stays exact and error-free
    a_detached = jax.lax.stop_gradient(a_std)
    w_raw, v_raw = jnp.linalg.eig(a_detached)
    if problem.which == "SM":
        idx = jnp.argsort(jnp.abs(w_raw))[:k_take]
    elif problem.which == "SR":
        idx = jnp.argsort(jnp.real(w_raw))[:k_take]
    else:
        idx = jnp.argsort(-jnp.real(w_raw))[:k_take]
    v_int_sel = jnp.real(v_raw[:, idx])
    full_vecs = jnp.zeros((n, k_take), dtype=jnp.float64).at[int_idx_arr, :].set(v_int_sel)
    if bc_indices:
        bc_idx_arr = jnp.asarray(bc_indices, dtype=jnp.int32)
        full_vecs = full_vecs.at[bc_idx_arr, :].set(jax.lax.stop_gradient(elim) @ v_int_sel)

    return EigenvalueSolution(
        domain=domain,
        backend="jax",
        n=n,
        nodes=x_phys,
        eigenvalues=sel_vals,
        eigenvectors=full_vecs,
        eigenfunctions=(),
    )


# ---------------------------------------------------------------------------
# Unified public entrypoints
# ---------------------------------------------------------------------------


@overload
def SpectralSolve(
    problem: ODEProblem | NonlinearODEProblem,
    *,
    backend: Literal["numpy", "jax"] = "numpy",
    n: int | None = None,
    tol: float = 1e-13,
    method: Literal["collocation", "ultraspherical"] = "collocation",
) -> SpectralSolution: ...


@overload
def SpectralSolve(
    problem: EigenvalueProblem,
    *,
    backend: Literal["numpy", "jax"] = "numpy",
    n: int | None = None,
    tol: float = 1e-13,
    method: Literal["collocation", "ultraspherical"] = "collocation",
) -> EigenvalueSolution: ...


def SpectralSolve(
    problem: ODEProblem | NonlinearODEProblem | EigenvalueProblem,
    *,
    backend: Literal["numpy", "jax"] = "numpy",
    n: int | None = None,
    tol: float = 1e-13,
    method: Literal["collocation", "ultraspherical"] = "collocation",
) -> SpectralSolution | EigenvalueSolution:
    """Solve a declarative linear BVP, nonlinear BVP, or differential eigenvalue problem.

    - ``backend="numpy"`` uses translated Chebfun kernels / shared Array-API kernels
      (adaptive degree doubling via ``standardChop`` for BVPs when ``n=None``).
    - ``backend="jax"`` executes a pure-JAX fixed-degree spectral solve differentiable
      end-to-end with ``jax.grad`` (linear BVPs via ``jnp.linalg.solve`` or ultraspherical
      ``ultraS``, nonlinear BVPs via ``jax.jacfwd`` + ``jax.lax.scan`` Newton, and
      differential eigenvalues via exact biorthogonal Hellmann-Feynman VJP).
    """
    if isinstance(problem, EigenvalueProblem):
        n_eig = 49 if n is None else int(n)
        if backend == "numpy":
            return _solve_eigenvalue_numpy(problem, n_eig)
        if backend == "jax":
            return _solve_eigenvalue_jax(problem, n_eig)
        msg = f"Unsupported SpectralSolve backend: {backend!r}"
        raise ValueError(msg)

    if isinstance(problem, NonlinearODEProblem):
        if backend == "numpy":
            return _solve_nonlinear_numpy(problem, n=n, tol=tol)
        if backend == "jax":
            return _solve_nonlinear_jax(problem, n=49 if n is None else int(n))
        msg = f"Unsupported SpectralSolve backend: {backend!r}"
        raise ValueError(msg)

    if backend == "numpy":
        return _solve_numpy(problem, n=n, tol=tol, method=method)
    if backend == "jax":
        return _solve_jax(problem, n=65 if n is None else int(n), method=method)
    msg = f"Unsupported SpectralSolve backend: {backend!r} (expected 'numpy' or 'jax')"
    raise ValueError(msg)
