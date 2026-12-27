"""Pythonic & MATLAB-compatible ``chebop`` facade backed by translated Chebfun v5 ``@chebop``.

When the full translated ``chebfun_target.translated.chebop`` stack is installed (CPython
and the ``full1d`` Pyodide bundle), all linear BVPs, nonlinear BVPs (damped Newton +
``@adchebfun``), periodic BVPs (``@trigcolloc`` / ``@trigspec``), ultraspherical solves
(``@ultraS``), differential eigenvalue problems (``eigs``), operator exponentials
(``expm``), coupled ODE systems, and IVPs (``@treeVar`` + ``scipy.integrate.solve_ivp``)
delegate directly to translated Chebfun v5.

In the compact ``lite`` Pyodide bundle (where only ``core1d`` + ``aaa`` are embedded to
stay under 600 KB), ``Chebop`` seamlessly uses a lightweight pure-Python Chebyshev
collocation fallback supporting linear BVPs, damped-Newton nonlinear BVPs, and
differential eigenvalue problems (``eigs``). Once ``chebfun_full1d.zip`` is lazy-loaded,
subsequent ``Chebop`` instances automatically upgrade to the full translated v5 stack.
"""

from __future__ import annotations

import importlib
import importlib.util
import inspect
from collections.abc import Callable
from typing import Any

import numpy as np
import scipy.linalg
from numpy.typing import NDArray

import matlab_runtime_numpy as ml
from chebfun_target.chebfun import Chebfun, Full1DRequiredError
from chebfun_target.chebtech2 import chebtech2, chebtech2_from_coeffs
from chebfun_target.translated.standardChop import standardChop

_V5_CACHE: tuple[Any, Any, Any] | None = None


def _get_v5_classes() -> tuple[Any, Any, Any] | None:
    """Return ``(chebfun_v5, chebop_v5, chebtech2_v5)`` if the full1d stack is installed."""
    global _V5_CACHE
    if _V5_CACHE is not None:
        return _V5_CACHE
    try:
        if importlib.util.find_spec("chebfun_target.translated.chebop") is None:
            return None
        if importlib.util.find_spec("chebfun_target.translated.chebop._class") is None:
            return None
        if importlib.util.find_spec("chebfun_target.translated.chebfun._class") is None:
            return None
    except ModuleNotFoundError:
        return None
    cf_mod = importlib.import_module("chebfun_target.translated.chebfun._class")
    op_mod = importlib.import_module("chebfun_target.translated.chebop._class")
    ct_mod = importlib.import_module("chebfun_target.translated.chebtech2._class")
    _V5_CACHE = (cf_mod.chebfun, op_mod.chebop, ct_mod.chebtech2)
    return _V5_CACHE


def reset_v5_cache() -> None:
    """Clear cached v5 availability check (called after lazy-loading ``full1d``)."""
    global _V5_CACHE
    _V5_CACHE = None
    importlib.invalidate_caches()


def has_full_chebop() -> bool:
    """Return True if the full translated Chebfun v5 ``@chebop`` stack is available."""
    return _get_v5_classes() is not None


def _to_v5_arg(val: Any) -> Any:
    """Convert Phase-5 ``Chebfun`` wrappers to translated ``chebfun_v5`` where needed."""
    v5_classes = _get_v5_classes()
    if v5_classes is None:
        return val
    chebfun_v5 = v5_classes[0]
    if isinstance(val, Chebfun):
        coeffs = np.asarray(val.coeffs, dtype=np.float64).reshape((-1, 1))
        dom = ml.ml_array(np.asarray(val.domain, dtype=np.float64).reshape((1, -1)))
        return chebfun_v5(coeffs, dom, "coeffs")
    return val


def _maybe_wrap_phase5_chebfun(sol: Any) -> Any:
    """Wrap single-piece smooth ``chebtech2`` scalar solutions in ``Chebfun`` for compatibility.

    Piecewise, periodic (``trigtech``), singular (``singfun``/``deltafun``), array-valued,
    and ``chebmatrix`` system solutions are returned directly as translated v5 objects.
    """
    v5_classes = _get_v5_classes()
    if v5_classes is None:
        return sol
    chebfun_v5, _, chebtech2_v5 = v5_classes
    if not isinstance(sol, chebfun_v5):
        return sol
    try:
        dom = np.asarray(ml.ml_getfield(sol, "domain"), dtype=np.float64).ravel()
        if dom.size != 2 or not np.all(np.isfinite(dom)):
            return sol
        funs = ml.ml_getfield(sol, "funs")
        if not isinstance(funs, list) or len(funs) != 1 or len(funs[0]) != 1:
            return sol
        f0 = funs[0][0]
        if type(f0).__name__ != "bndfun":
            return sol
        onefun = ml.ml_getfield(f0, "onefun")
        if not isinstance(onefun, chebtech2_v5):
            return sol
        coeffs = np.asarray(ml.ml_getfield(onefun, "coeffs"), dtype=np.float64)
        if coeffs.ndim != 2 or coeffs.shape[1] != 1 or np.iscomplexobj(coeffs):
            return sol
        return Chebfun(domain=(float(dom[0]), float(dom[1])), tech=chebtech2_from_coeffs(coeffs))
    except Exception:
        return sol


def _normalize_domain_arg(a: Any, b: Any) -> Any:
    if b is None:
        arr = np.asarray(ml.ml_array(a), dtype=np.float64).ravel()
        if arr.size >= 2:
            return ml.ml_array(arr.reshape((1, -1)))
        return ml.ml_array(np.array([[-1.0, 1.0]], dtype=np.float64))
    return ml.ml_array(
        np.array([[float(ml.ml_scalar(a)), float(ml.ml_scalar(b))]], dtype=np.float64)
    )


# ---------------------------------------------------------------------------
# Lightweight Chebyshev collocation fallback for ``lite`` Pyodide bundle
# ---------------------------------------------------------------------------


def _lite_diffmat(n: int, order: int, domain: tuple[float, float]) -> NDArray[np.float64]:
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
    d1 *= 2.0 / (domain[1] - domain[0])
    out = d1
    for _ in range(order - 1):
        out = out @ d1
    return np.asarray(out, dtype=np.float64)


class _LiteCollocFun(ml.MatlabObject):
    """Chebyshev collocation grid function for lightweight ``lite`` ``Chebop`` solves."""

    def __init__(
        self,
        vals: NDArray[np.float64],
        domain: tuple[float, float],
        d_cache: dict[int, NDArray[np.float64]],
        quad_w: NDArray[np.float64],
    ) -> None:
        self.vals: NDArray[np.float64] = np.asarray(vals, dtype=np.float64).reshape((-1, 1))
        self.domain = domain
        self._d_cache = d_cache
        self._quad_w = quad_w

    def _dmat(self, k: int) -> NDArray[np.float64]:
        if k not in self._d_cache:
            self._d_cache[k] = _lite_diffmat(self.vals.shape[0], k, self.domain)
        return self._d_cache[k]

    def _as_vals(self, other: Any) -> NDArray[np.float64]:
        if isinstance(other, _LiteCollocFun):
            return other.vals
        if isinstance(other, Chebfun):
            a, b = self.domain
            t = np.asarray(chebtech2.chebpts(self.vals.shape[0]), dtype=np.float64)
            x_phys = 0.5 * (b - a) * t + 0.5 * (a + b)
            return np.asarray(other(x_phys), dtype=np.float64).reshape((-1, 1))
        arr = np.asarray(ml.ml_array(other), dtype=np.float64)
        if arr.size == 1:
            return np.full_like(self.vals, float(arr.reshape(-1)[0]))
        return arr.reshape(self.vals.shape)

    def _wrap(self, v: NDArray[np.float64]) -> _LiteCollocFun:
        return _LiteCollocFun(v, self.domain, self._d_cache, self._quad_w)

    def diff(self, k: Any = 1) -> _LiteCollocFun:
        k_int = ml.ml_int(k)
        return self._wrap(self._dmat(k_int) @ self.vals)

    def sum(self) -> NDArray[np.float64]:
        return ml.ml_array(float((self._quad_w @ self.vals)[0, 0]))

    def compose(self, fn: Callable[[Any], Any]) -> _LiteCollocFun:
        return self._wrap(np.asarray(fn(self.vals), dtype=np.float64))

    def feval(self, x: Any) -> NDArray[np.float64]:
        xv = float(ml.ml_scalar(x))
        a, b = self.domain
        if abs(xv - a) <= 1e-12:
            return ml.ml_array(float(self.vals[0, 0]))
        if abs(xv - b) <= 1e-12:
            return ml.ml_array(float(self.vals[-1, 0]))
        coeffs = np.asarray(chebtech2.vals2coeffs(self.vals), dtype=np.float64)
        cf = Chebfun(domain=self.domain, tech=chebtech2_from_coeffs(coeffs))
        return cf(xv)

    def __call__(self, x: Any) -> NDArray[np.float64]:
        return self.feval(x)

    def __neg__(self) -> _LiteCollocFun:
        return self._wrap(-self.vals)

    def __pos__(self) -> _LiteCollocFun:
        return self._wrap(+self.vals)

    def __add__(self, other: Any) -> _LiteCollocFun:
        return self._wrap(self.vals + self._as_vals(other))

    def __radd__(self, other: Any) -> _LiteCollocFun:
        return self._wrap(self._as_vals(other) + self.vals)

    def __sub__(self, other: Any) -> _LiteCollocFun:
        return self._wrap(self.vals - self._as_vals(other))

    def __rsub__(self, other: Any) -> _LiteCollocFun:
        return self._wrap(self._as_vals(other) - self.vals)

    def __mul__(self, other: Any) -> _LiteCollocFun:
        return self._wrap(self.vals * self._as_vals(other))

    def __rmul__(self, other: Any) -> _LiteCollocFun:
        return self._wrap(self._as_vals(other) * self.vals)

    def __truediv__(self, other: Any) -> _LiteCollocFun:
        return self._wrap(self.vals / self._as_vals(other))

    def __rtruediv__(self, other: Any) -> _LiteCollocFun:
        return self._wrap(self._as_vals(other) / self.vals)

    def __pow__(self, exponent: Any) -> _LiteCollocFun:
        return self._wrap(np.power(self.vals, self._as_vals(exponent)))

    def __rpow__(self, base: Any) -> _LiteCollocFun:
        return self._wrap(np.power(self._as_vals(base), self.vals))


def _call_op_fn(fn: Callable[..., Any], x_fn: _LiteCollocFun, u_fn: _LiteCollocFun) -> Any:
    try:
        params = [
            p
            for p in inspect.signature(fn).parameters.values()
            if p.kind
            in (inspect.Parameter.POSITIONAL_ONLY, inspect.Parameter.POSITIONAL_OR_KEYWORD)
        ]
        nargs = len(params)
    except (TypeError, ValueError):
        nargs = 2
    if nargs <= 1:
        return fn(u_fn)
    return fn(x_fn, u_fn)


def _eval_bc_residual(
    bc_spec: Any,
    side: str,
    x_fn: _LiteCollocFun,
    u_fn: _LiteCollocFun,
) -> list[float]:
    if bc_spec is None:
        return []
    if isinstance(bc_spec, str):
        msg = (
            f"Boundary condition {bc_spec!r} requires the 'full1d' bundle. "
            "Load full1d (chebfun_full1d.zip) to use periodic or advanced chebop BCs."
        )
        raise Full1DRequiredError(msg)
    idx = 0 if side == "left" else -1
    if callable(bc_spec):
        res = _call_op_fn(bc_spec, x_fn, u_fn)
        if isinstance(res, _LiteCollocFun):
            return [float(res.vals[idx, 0])]
        if isinstance(res, (list, tuple)):
            out: list[float] = []
            for item in res:
                if isinstance(item, _LiteCollocFun):
                    out.append(float(item.vals[idx, 0]))
                else:
                    out.append(float(ml.ml_scalar(item)))
            return out
        arr = np.asarray(ml.ml_array(res), dtype=np.float64).ravel()
        return [float(v) for v in arr]
    arr = np.asarray(ml.ml_array(bc_spec), dtype=np.float64).ravel()
    out = []
    for k, target in enumerate(arr):
        du = u_fn if k == 0 else u_fn.diff(k)
        out.append(float(du.vals[idx, 0] - target))
    return out


def _lite_assemble_residual(
    op_fn: Callable[..., Any],
    lbc: Any,
    rbc: Any,
    bc: Any,
    rhs: Any,
    u_vec: NDArray[np.float64],
    x_phys: NDArray[np.float64],
    domain: tuple[float, float],
    d_cache: dict[int, NDArray[np.float64]],
    quad_w: NDArray[np.float64],
) -> tuple[NDArray[np.float64], list[int]]:
    n = u_vec.shape[0]
    x_fn = _LiteCollocFun(x_phys, domain, d_cache, quad_w)
    u_fn = _LiteCollocFun(u_vec, domain, d_cache, quad_w)

    lu = _call_op_fn(op_fn, x_fn, u_fn)
    lu_vals = lu.vals if isinstance(lu, _LiteCollocFun) else u_fn._as_vals(lu)
    rhs_vals = u_fn._as_vals(rhs)
    res = (lu_vals - rhs_vals).reshape(-1).copy()

    l_res = _eval_bc_residual(lbc, "left", x_fn, u_fn)
    r_res = _eval_bc_residual(rbc, "right", x_fn, u_fn)
    g_res = _eval_bc_residual(bc, "left", x_fn, u_fn)

    bc_rows: list[int] = []
    row_cursor_l = 0
    for val in l_res:
        res[row_cursor_l] = val
        bc_rows.append(row_cursor_l)
        row_cursor_l += 1
    row_cursor_r = n - 1
    for val in r_res:
        res[row_cursor_r] = val
        bc_rows.append(row_cursor_r)
        row_cursor_r -= 1
    for val in g_res:
        res[row_cursor_l] = val
        bc_rows.append(row_cursor_l)
        row_cursor_l += 1
    return res, bc_rows


def _lite_jacobian(
    residual_fn: Callable[[NDArray[np.float64]], NDArray[np.float64]],
    u_vec: NDArray[np.float64],
    r0: NDArray[np.float64],
) -> NDArray[np.float64]:
    n = u_vec.shape[0]
    jac = np.zeros((n, n), dtype=np.float64)
    eps_fd = 1e-7
    for j in range(n):
        h = eps_fd * max(1.0, abs(float(u_vec[j, 0])))
        u_p = u_vec.copy()
        u_p[j, 0] += h
        r_p = residual_fn(u_p)
        jac[:, j] = (r_p - r0) / h
    return jac


def _lite_solve_fixed(
    op_fn: Callable[..., Any],
    domain: tuple[float, float],
    lbc: Any,
    rbc: Any,
    bc: Any,
    rhs: Any,
    init: Any,
    n: int,
) -> tuple[NDArray[np.float64], NDArray[np.float64], float]:
    with ml.nargout_context(1):
        a, b = domain
        t_unit = np.asarray(chebtech2.chebpts(n), dtype=np.float64)
        x_phys = 0.5 * (b - a) * t_unit + 0.5 * (a + b)
        quad_w = np.asarray(np.real(chebtech2.quadwts(n)), dtype=np.float64) * (0.5 * (b - a))
        d_cache: dict[int, NDArray[np.float64]] = {}

        if isinstance(init, Chebfun):
            u_vec = np.asarray(init(x_phys), dtype=np.float64).reshape((n, 1))
        elif callable(init):
            u_vec = np.asarray(ml.ml_array(init(x_phys)), dtype=np.float64).reshape((n, 1))
        elif init is not None:
            arr = np.asarray(ml.ml_array(init), dtype=np.float64)
            u_vec = (
                np.full((n, 1), float(arr.reshape(-1)[0]), dtype=np.float64)
                if arr.size == 1
                else arr.reshape((n, 1)).copy()
            )
        else:
            u_vec = np.zeros((n, 1), dtype=np.float64)

        def _res(u_in: NDArray[np.float64]) -> NDArray[np.float64]:
            r, _ = _lite_assemble_residual(
                op_fn, lbc, rbc, bc, rhs, u_in, x_phys, domain, d_cache, quad_w
            )
            return r

        r = _res(u_vec)
        norm_r = float(np.linalg.norm(r, ord=np.inf)) if np.all(np.isfinite(r)) else float("inf")
        for _ in range(30):
            if not np.isfinite(norm_r) or norm_r <= 1e-12:
                break
            jac = _lite_jacobian(_res, u_vec, r)
            step = np.linalg.solve(jac, -r).reshape((n, 1))
            step_norm = float(np.linalg.norm(step, ord=np.inf))

            # Backtracking damped Newton line search
            alpha = 1.0
            best_u = u_vec + step
            best_r = _res(best_u)
            best_norm = (
                float(np.linalg.norm(best_r, ord=np.inf))
                if np.all(np.isfinite(best_r))
                else float("inf")
            )
            while best_norm > (1.0 - 1e-4 * alpha) * norm_r and alpha > 1e-4:
                alpha *= 0.5
                cand_u = u_vec + alpha * step
                cand_r = _res(cand_u)
                cand_norm = (
                    float(np.linalg.norm(cand_r, ord=np.inf))
                    if np.all(np.isfinite(cand_r))
                    else float("inf")
                )
                if cand_norm < best_norm:
                    best_u, best_r, best_norm = cand_u, cand_r, cand_norm
            u_vec, r, norm_r = best_u, best_r, best_norm
            if step_norm <= 1e-12 * max(1.0, float(np.linalg.norm(u_vec, ord=np.inf))):
                break

        coeffs = np.asarray(chebtech2.vals2coeffs(u_vec), dtype=np.float64)
        return u_vec, coeffs, norm_r


def _lite_eigs(
    op_fn: Callable[..., Any],
    domain: tuple[float, float],
    lbc: Any,
    rbc: Any,
    bc: Any,
    k: int = 6,
    sigma: Any = None,
    n: int = 65,
) -> Any:
    req = ml.nargout()
    with ml.nargout_context(1):
        a, b = domain
        t_unit = np.asarray(chebtech2.chebpts(n), dtype=np.float64)
        x_phys = 0.5 * (b - a) * t_unit + 0.5 * (a + b)
        quad_w = np.asarray(np.real(chebtech2.quadwts(n)), dtype=np.float64) * (0.5 * (b - a))
        d_cache: dict[int, NDArray[np.float64]] = {}

        u0 = np.zeros((n, 1), dtype=np.float64)
        r0, bc_rows = _lite_assemble_residual(
            op_fn, lbc, rbc, bc, 0.0, u0, x_phys, domain, d_cache, quad_w
        )

        def _res_homog(u_in: NDArray[np.float64]) -> NDArray[np.float64]:
            r, _ = _lite_assemble_residual(
                op_fn, lbc, rbc, bc, 0.0, u_in, x_phys, domain, d_cache, quad_w
            )
            return r

        a_mat = _lite_jacobian(_res_homog, u0, r0)
        m_mat = np.eye(n, dtype=np.float64)
        for row in bc_rows:
            m_mat[row, :] = 0.0

        eigvals, eigvecs = scipy.linalg.eig(a_mat, m_mat)
        finite_mask = np.isfinite(eigvals) & (np.abs(eigvals) < 1e10)
        vals = eigvals[finite_mask]
        vecs = eigvecs[:, finite_mask]

        if sigma is None or (isinstance(sigma, str) and sigma.lower() in ("sm", "smallestabs")):
            order = np.argsort(np.abs(vals))
        elif isinstance(sigma, str) and sigma.lower() in ("sr", "smallestreal"):
            order = np.argsort(np.real(vals))
        elif isinstance(sigma, str) and sigma.lower() in ("lr", "largestreal"):
            order = np.argsort(-np.real(vals))
        else:
            target = complex(ml.ml_scalar(sigma))
            order = np.argsort(np.abs(vals - target))

        k_take = min(int(k), vals.size)
        sel_vals = vals[order[:k_take]]
        sel_vecs = vecs[:, order[:k_take]]
        if np.max(np.abs(np.imag(sel_vals))) < 1e-10:
            sel_vals = np.real(sel_vals)
            sel_vecs = np.real(sel_vecs)

        if req <= 1:
            return ml.ml_array(sel_vals.reshape((-1, 1)))

        # Normalize eigenfunctions in L2 on domain and return (list of Chebfun, diag(D))
        efuns: list[Chebfun] = []
        for j in range(k_take):
            v = np.real(sel_vecs[:, j : j + 1])
            l2 = float(np.sqrt(max(float((quad_w @ (v * v))[0, 0]), 1e-30)))
            v = v / l2
            if float(v[np.argmax(np.abs(v)), 0]) < 0.0:
                v = -v
            c = np.asarray(chebtech2.vals2coeffs(v), dtype=np.float64)
            efuns.append(Chebfun(domain=domain, tech=chebtech2_from_coeffs(c)))
        return (efuns, np.diag(sel_vals))


class Chebop(ml.MatlabObject):
    """MATLAB- & Python-compatible 1D ``chebop`` (full v5 stack with ``lite`` fallback)."""

    def __init__(
        self,
        a: Any = -1.0,
        b: Any = None,
        *,
        op: Callable[..., Any] | None = None,
        lbc: Any = None,
        rbc: Any = None,
        bc: Any = None,
        init: Any = None,
    ) -> None:
        v5_classes = _get_v5_classes()
        if v5_classes is not None:
            chebop_v5 = v5_classes[1]
            if isinstance(a, chebop_v5):
                v5 = a
            elif callable(a) and op is None:
                op = a
                dom_arr = (
                    ml.ml_array(np.array([[-1.0, 1.0]], dtype=np.float64))
                    if b is None
                    else _normalize_domain_arg(b, None)
                )
                v5 = chebop_v5(dom_arr)
            else:
                dom_arr = _normalize_domain_arg(a, b)
                v5 = chebop_v5(dom_arr)

            if op is not None:
                v5 = ml.ml_setfield(v5, "op", op)
            if lbc is not None:
                v5 = ml.ml_setfield(v5, "lbc", _to_v5_arg(lbc))
            if rbc is not None:
                v5 = ml.ml_setfield(v5, "rbc", _to_v5_arg(rbc))
            if bc is not None:
                v5 = ml.ml_setfield(v5, "bc", _to_v5_arg(bc))
            if init is not None:
                v5 = ml.ml_setfield(v5, "init", _to_v5_arg(init))
            object.__setattr__(self, "_v5", v5)
            return

        # Lite fallback state (no translated @chebop installed)
        if callable(a) and op is None:
            op = a
            dom_arr = (
                np.array([-1.0, 1.0], dtype=np.float64)
                if b is None
                else np.asarray(_normalize_domain_arg(b, None), dtype=np.float64).ravel()
            )
        else:
            dom_arr = np.asarray(_normalize_domain_arg(a, b), dtype=np.float64).ravel()
        object.__setattr__(self, "_v5", None)
        object.__setattr__(
            self,
            "_lite",
            {
                "domain": (float(dom_arr[0]), float(dom_arr[-1])),
                "op": op,
                "lbc": lbc,
                "rbc": rbc,
                "bc": bc,
                "init": init,
            },
        )

    def _get_v5(self) -> Any:
        return object.__getattribute__(self, "_v5")

    def _get_lite(self) -> dict[str, Any]:
        lite: dict[str, Any] = object.__getattribute__(self, "_lite")
        return lite

    @property
    def domain(self) -> Any:
        v5 = self._get_v5()
        if v5 is None:
            return self._get_lite()["domain"]
        dom = np.asarray(ml.ml_getfield(v5, "domain"), dtype=np.float64).ravel()
        if dom.size == 2:
            return (float(dom[0]), float(dom[1]))
        return dom.reshape((1, -1))

    @domain.setter
    def domain(self, val: Any) -> None:
        v5 = self._get_v5()
        dom_arr = _normalize_domain_arg(val, None)
        if v5 is None:
            arr = np.asarray(dom_arr, dtype=np.float64).ravel()
            self._get_lite()["domain"] = (float(arr[0]), float(arr[-1]))
            return
        object.__setattr__(self, "_v5", ml.ml_setfield(v5, "domain", dom_arr))

    def __getattr__(self, name: str) -> Any:
        v5 = self._get_v5()
        if v5 is None:
            lite = self._get_lite()
            if name in lite:
                return lite[name]
            msg = f"'Chebop' (lite) has no attribute {name!r}"
            raise AttributeError(msg)
        if name in ("op", "lbc", "rbc", "bc", "init", "maxnorm", "numVars", "scale"):
            return ml.ml_getfield(v5, name, False)
        return getattr(v5, name)

    def __setattr__(self, name: str, value: Any) -> None:
        if name in ("_v5", "_lite"):
            object.__setattr__(self, name, value)
            return
        v5 = self._get_v5()
        if v5 is None:
            if name == "domain":
                arr = np.asarray(_normalize_domain_arg(value, None), dtype=np.float64).ravel()
                self._get_lite()["domain"] = (float(arr[0]), float(arr[-1]))
            else:
                self._get_lite()[name] = value
            return
        if name == "domain":
            dom_arr = _normalize_domain_arg(value, None)
            object.__setattr__(self, "_v5", ml.ml_setfield(v5, "domain", dom_arr))
            return
        v5 = ml.ml_setfield(v5, name, _to_v5_arg(value))
        object.__setattr__(self, "_v5", v5)

    def copy(self) -> Chebop:
        cloned = object.__new__(Chebop)
        v5 = self._get_v5()
        if v5 is None:
            object.__setattr__(cloned, "_v5", None)
            object.__setattr__(cloned, "_lite", dict(self._get_lite()))
            return cloned
        object.__setattr__(cloned, "_v5", ml.ml_copy(v5))
        return cloned

    def solve(self, rhs: Any = 0.0, *extra: Any, pref: Any = None) -> Any:
        """Solve ``L[u] = rhs`` (BVP, nonlinear BVP, periodic BVP, system, or IVP)."""
        v5 = self._get_v5()
        if v5 is None:
            lite = self._get_lite()
            op_fn = lite["op"]
            if op_fn is None:
                msg = "Chebop.op must be set before solving."
                raise ValueError(msg)
            has_lbc = lite["lbc"] is not None
            has_rbc = lite["rbc"] is not None
            has_bc = lite["bc"] is not None
            if (has_lbc and not has_rbc and not has_bc) or (
                has_rbc and not has_lbc and not has_bc
            ):
                msg = (
                    "Initial-value and final-value problems (IVPs/FVPs) require the 'full1d' "
                    "bundle (@treeVar + ode113 time-stepping)."
                )
                raise Full1DRequiredError(msg)
            try:
                pos_params = [
                    p
                    for p in inspect.signature(op_fn).parameters.values()
                    if p.kind
                    in (
                        inspect.Parameter.POSITIONAL_ONLY,
                        inspect.Parameter.POSITIONAL_OR_KEYWORD,
                    )
                ]
                if len(pos_params) > 2:
                    msg = "Coupled ODE systems require the 'full1d' bundle."
                    raise Full1DRequiredError(msg)
            except (TypeError, ValueError):
                pass

            dom = lite["domain"]
            init = lite["init"]
            n = 17
            coeffs = np.zeros((1, 1), dtype=np.float64)
            converged = False
            last_norm_r = float("inf")
            while n <= 257:
                try:
                    u_vec, coeffs, last_norm_r = _lite_solve_fixed(
                        op_fn, dom, lite["lbc"], lite["rbc"], lite["bc"], rhs, init, n
                    )
                except np.linalg.LinAlgError as exc:
                    msg = (
                        "Chebop (lite) encountered a singular collocation system; "
                        "upgrading to the 'full1d' bundle."
                    )
                    raise Full1DRequiredError(msg) from exc
                if not np.all(np.isfinite(coeffs)) or not np.isfinite(last_norm_r):
                    msg = (
                        "Chebop (lite) produced non-finite iterates; "
                        "upgrading to the 'full1d' bundle."
                    )
                    raise Full1DRequiredError(msg)
                cutoff = ml.ml_int(standardChop(coeffs, 1e-12))
                u_scale = max(1.0, float(np.linalg.norm(u_vec, ord=np.inf)))
                if cutoff < n and last_norm_r <= 1e-6 * u_scale:
                    coeffs = coeffs[:cutoff, :]
                    converged = True
                    break
                init = Chebfun(domain=dom, tech=chebtech2_from_coeffs(coeffs))
                n = 2 * (n - 1) + 1
            if not converged:
                msg = (
                    "Chebop (lite) did not converge within 257 collocation points "
                    f"(residual={last_norm_r:.2e}); upgrading to the 'full1d' bundle."
                )
                raise Full1DRequiredError(msg)
            return Chebfun(domain=dom, tech=chebtech2_from_coeffs(coeffs))

        args: list[Any] = [_to_v5_arg(rhs), *extra]
        if pref is not None:
            args.append(pref)
        sol = ml.ml_mldivide(v5, *args)
        if isinstance(sol, tuple):
            return tuple(_maybe_wrap_phase5_chebfun(s) for s in sol)
        return _maybe_wrap_phase5_chebfun(sol)

    def mldivide(self, rhs: Any = 0.0, *extra: Any) -> Any:
        return self.solve(rhs, *extra)

    def __mldivide__(self, rhs: Any) -> Any:
        return self.solve(rhs)

    def eigs(self, *args: Any) -> Any:
        """Compute eigenvalues (and eigenfunctions when ``nargout == 2``) of this operator."""
        v5 = self._get_v5()
        if v5 is None:
            lite = self._get_lite()
            op_fn = lite["op"]
            if op_fn is None:
                msg = "Chebop.op must be set before calling eigs()."
                raise ValueError(msg)
            k = ml.ml_int(args[0]) if len(args) >= 1 else 6
            sigma = args[1] if len(args) >= 2 else None
            return _lite_eigs(op_fn, lite["domain"], lite["lbc"], lite["rbc"], lite["bc"], k, sigma)
        return ml.eigs(v5, *args)

    def expm(self, t: Any, u0: Any, *args: Any) -> Any:
        """Compute operator exponential ``expm(L, t, u0)``."""
        v5 = self._get_v5()
        if v5 is None:
            msg = "chebop.expm requires the 'full1d' bundle."
            raise Full1DRequiredError(msg)
        return ml.expm(v5, t, _to_v5_arg(u0), *args)

    def linearize(self, *args: Any) -> Any:
        v5 = self._get_v5()
        if v5 is None:
            msg = "chebop.linearize requires the 'full1d' bundle."
            raise Full1DRequiredError(msg)
        return ml.ml_dispatch("linearize", v5, *(_to_v5_arg(a) for a in args))

    def __call__(self, *args: Any) -> Any:
        v5 = self._get_v5()
        if v5 is None:
            lite = self._get_lite()
            op_fn = lite["op"]
            if op_fn is None:
                msg = "Chebop.op is not defined."
                raise ValueError(msg)
            dom = lite["domain"]
            u_arg = args[0]
            if isinstance(u_arg, Chebfun):
                x_cf = Chebfun("x", dom)
                try:
                    nargs = len(inspect.signature(op_fn).parameters)
                except (TypeError, ValueError):
                    nargs = 2
                return op_fn(u_arg) if nargs <= 1 else op_fn(x_cf, u_arg)
            return op_fn(*args)
        return ml.feval(v5, *(_to_v5_arg(a) for a in args))

    def __repr__(self) -> str:
        v5 = self._get_v5()
        if v5 is None:
            a, b = self._get_lite()["domain"]
            return f"chebop (lite) on [{a:g}, {b:g}]"
        dom = np.asarray(ml.ml_getfield(v5, "domain"), dtype=np.float64).ravel()
        dom_str = f"[{dom[0]:g}, {dom[-1]:g}]" if dom.size >= 2 else "[]"
        return f"chebop on {dom_str}"


def chebop(a: Any = -1.0, b: Any = None, **kwargs: Any) -> Chebop:
    """MATLAB-compatible constructor ``chebop(a, b)``, ``chebop([a, b])``, or ``chebop(op)``."""
    return Chebop(a, b, **kwargs)
