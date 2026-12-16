"""MATLAB-compatible ``chebop`` linear BVP solver built on translated ``chebtech2`` kernels."""

from __future__ import annotations

import inspect
from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

import numpy as np
from numpy.typing import NDArray

import matlab_runtime_numpy as ml
from chebfun_target.chebfun import Chebfun
from chebfun_target.chebtech2 import chebtech2, chebtech2_from_coeffs
from chebfun_target.translated.standardChop import standardChop


@dataclass(frozen=True, slots=True)
class _OpTerm:
    order: int
    coeff: Any  # scalar, array, or callable(x)


class _LinearExpr(ml.MatlabObject):
    """Symbolic tracer for linear differential expressions ``L.op = @(x, u) ...``."""

    def __init__(self, terms: tuple[_OpTerm, ...], const: Any = 0.0) -> None:
        self.terms = terms
        self.const = const

    def diff(self, k: Any = 1) -> _LinearExpr:
        order = ml.ml_int(k)
        return _LinearExpr(
            terms=tuple(_OpTerm(t.order + order, t.coeff) for t in self.terms),
            const=0.0,
        )

    def _scale(self, factor: Any) -> _LinearExpr:
        scaled: list[_OpTerm] = []
        for t in self.terms:
            if callable(factor) or callable(t.coeff):
                f_val = factor
                c_val = t.coeff

                def _mul(x: Any, _f: Any = f_val, _c: Any = c_val) -> Any:
                    fv = _f(x) if callable(_f) else _f
                    cv = _c(x) if callable(_c) else _c
                    return ml.ml_times(fv, cv)

                scaled.append(_OpTerm(t.order, _mul))
            else:
                scaled.append(_OpTerm(t.order, ml.ml_times(factor, t.coeff)))
        new_const = (
            (lambda x, _f=factor, _c=self.const: ml.ml_times(
                _f(x) if callable(_f) else _f, _c(x) if callable(_c) else _c
            ))
            if (callable(factor) or callable(self.const))
            else ml.ml_times(factor, self.const)
        )
        return _LinearExpr(tuple(scaled), new_const)

    def __neg__(self) -> _LinearExpr:
        return self._scale(-1.0)

    def __pos__(self) -> _LinearExpr:
        return self

    def __mul__(self, other: Any) -> _LinearExpr:
        return self._scale(other)

    def __rmul__(self, other: Any) -> _LinearExpr:
        return self._scale(other)

    def __truediv__(self, other: Any) -> _LinearExpr:
        return self._scale(1.0 / float(ml.ml_scalar(other)))

    def __add__(self, other: Any) -> _LinearExpr:
        if isinstance(other, _LinearExpr):
            c = _combine_add(self.const, other.const)
            return _LinearExpr((*self.terms, *other.terms), c)
        return _LinearExpr(self.terms, _combine_add(self.const, other))

    def __radd__(self, other: Any) -> _LinearExpr:
        return self.__add__(other)

    def __sub__(self, other: Any) -> _LinearExpr:
        if isinstance(other, _LinearExpr):
            return self + (-other)
        neg_other = (lambda x, _o=other: ml.ml_neg(_o(x))) if callable(other) else ml.ml_neg(other)
        return self + neg_other

    def __rsub__(self, other: Any) -> _LinearExpr:
        return (-self).__add__(other)


def _combine_add(a: Any, b: Any) -> Any:
    if callable(a) or callable(b):
        def _added(x: Any) -> Any:
            av = a(x) if callable(a) else a
            bv = b(x) if callable(b) else b
            return ml.ml_add(av, bv)

        return _added
    return ml.ml_add(a, b)


def _diffmat(n: int, order: int, domain: tuple[float, float]) -> NDArray[np.float64]:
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
    a, b = domain
    d1 *= 2.0 / (b - a)
    if order == 1:
        return np.asarray(d1, dtype=np.float64)
    out = d1
    for _ in range(order - 1):
        out = out @ d1
    return np.asarray(out, dtype=np.float64)


def _eval_on_grid(val: Any, x_phys: NDArray[np.float64]) -> NDArray[np.float64]:
    if isinstance(val, Chebfun):
        return np.asarray(val(x_phys), dtype=np.float64).reshape(x_phys.shape)
    if callable(val):
        arr = np.asarray(val(x_phys), dtype=np.float64)
        if arr.size == 1:
            return np.full(x_phys.shape, float(arr.reshape(-1)[0]), dtype=np.float64)
        return arr.reshape(x_phys.shape)
    arr = np.asarray(ml.ml_array(val), dtype=np.float64)
    if arr.size == 1:
        return np.full(x_phys.shape, float(arr.reshape(-1)[0]), dtype=np.float64)
    return arr.reshape(x_phys.shape)


class Chebop(ml.MatlabObject):
    """MATLAB-compatible 1D linear ``chebop`` for ``L = chebop(a, b); u = L \\ rhs``."""

    def __init__(
        self,
        a: Any = -1.0,
        b: Any = None,
        *,
        op: Callable[..., Any] | None = None,
        lbc: Any = None,
        rbc: Any = None,
    ) -> None:
        if callable(a) and op is None:
            op = a
            if b is None:
                self.domain: tuple[float, float] = (-1.0, 1.0)
            else:
                dom = np.asarray(ml.ml_array(b), dtype=np.float64).ravel()
                self.domain = (float(dom[0]), float(dom[1])) if dom.size == 2 else (-1.0, 1.0)
        elif b is None:
            dom = np.asarray(ml.ml_array(a), dtype=np.float64).ravel()
            if dom.size == 2:
                self.domain = (float(dom[0]), float(dom[1]))
            else:
                self.domain = (-1.0, 1.0)
        else:
            self.domain = (float(ml.ml_scalar(a)), float(ml.ml_scalar(b)))
        self.op: Callable[..., Any] | None = op
        self.lbc: Any = lbc
        self.rbc: Any = rbc

    def _trace_operator(self) -> _LinearExpr:
        if self.op is None:
            msg = "chebop.op must be assigned before solving (e.g. L.op = @(x, u) ...)"
            raise ValueError(msg)
        u_sym = _LinearExpr((_OpTerm(0, 1.0),))
        x_sym = Chebfun("x", self.domain)
        sig = inspect.signature(self.op)
        n_params = len(sig.parameters)
        traced = self.op(u_sym) if n_params == 1 else self.op(x_sym, u_sym)
        if not isinstance(traced, _LinearExpr):
            msg = "chebop.op must return a linear differential expression in u"
            raise TypeError(msg)
        return traced

    def _extract_bc_row(
        self, bc: Any, row_idx: int, n: int, d1: NDArray[np.float64]
    ) -> tuple[NDArray[np.float64], float]:
        if callable(bc):
            u_sym = _LinearExpr((_OpTerm(0, 1.0),))
            traced = bc(u_sym)
            if not isinstance(traced, _LinearExpr):
                msg = "Boundary condition callable must return a linear expression in u"
                raise TypeError(msg)
            row = np.zeros(n, dtype=np.float64)
            for term in traced.terms:
                c_val = float(ml.ml_scalar(term.coeff))
                if term.order == 0:
                    row[row_idx] += c_val
                elif term.order == 1:
                    row += c_val * d1[row_idx, :]
                else:
                    dk = _diffmat(n, term.order, self.domain)
                    row += c_val * dk[row_idx, :]
            rhs_val = -float(ml.ml_scalar(traced.const))
            return row, rhs_val

        # Scalar Dirichlet BC: u(x_bc) = bc
        row = np.zeros(n, dtype=np.float64)
        row[row_idx] = 1.0
        return row, float(ml.ml_scalar(bc))

    def _solve_fixed(self, rhs: Any, n: int) -> Chebfun:
        traced = self._trace_operator()
        a, b = self.domain
        t_unit = np.asarray(chebtech2.chebpts(n), dtype=np.float64)
        x_phys = 0.5 * (b - a) * t_unit + 0.5 * (a + b)

        op_mat = np.zeros((n, n), dtype=np.float64)
        d_cache: dict[int, NDArray[np.float64]] = {}
        for term in traced.terms:
            if term.order not in d_cache:
                d_cache[term.order] = _diffmat(n, term.order, self.domain)
            c_vec = _eval_on_grid(term.coeff, x_phys).reshape(-1)
            op_mat += c_vec[:, None] * d_cache[term.order]

        rhs_vec = _eval_on_grid(rhs, x_phys) - _eval_on_grid(traced.const, x_phys)
        rhs_vec = rhs_vec.reshape((n, 1))

        d1 = d_cache.get(1)
        if self.lbc is not None:
            if d1 is None:
                d1 = _diffmat(n, 1, self.domain)
            row, val = self._extract_bc_row(self.lbc, 0, n, d1)
            op_mat[0, :] = row
            rhs_vec[0, 0] = val

        if self.rbc is not None:
            if d1 is None:
                d1 = _diffmat(n, 1, self.domain)
            row, val = self._extract_bc_row(self.rbc, n - 1, n, d1)
            op_mat[n - 1, :] = row
            rhs_vec[n - 1, 0] = val

        u_vals = np.asarray(ml.linsolve(op_mat, rhs_vec), dtype=np.float64)
        coeffs = np.asarray(chebtech2.vals2coeffs(u_vals), dtype=np.float64)
        return Chebfun(domain=self.domain, tech=chebtech2_from_coeffs(coeffs))

    def solve(self, rhs: Any, *, tol: float = 1e-13, max_n: int = 513) -> Chebfun:
        """Adaptively solve ``L[u] = rhs`` via translated ``standardChop`` convergence."""
        n = 17
        sol = self._solve_fixed(rhs, n)
        while n <= max_n:
            sol = self._solve_fixed(rhs, n)
            cutoff = ml.ml_int(standardChop(sol.coeffs, tol))
            if cutoff < n:
                return Chebfun(
                    domain=self.domain,
                    tech=chebtech2_from_coeffs(sol.coeffs[:cutoff, :].copy()),
                )
            n = 2 * (n - 1) + 1
        return sol

    def __mldivide__(self, rhs: Any) -> Chebfun:
        return self.solve(rhs)

    def __repr__(self) -> str:
        a, b = self.domain
        return f"chebop on [{a:g}, {b:g}] (lbc={self.lbc!r}, rbc={self.rbc!r})"


def chebop(a: Any = -1.0, b: Any = None, **kwargs: Any) -> Chebop:
    """MATLAB-compatible constructor ``L = chebop(a, b)`` or ``L = chebop([a, b])``."""
    return Chebop(a, b, **kwargs)
