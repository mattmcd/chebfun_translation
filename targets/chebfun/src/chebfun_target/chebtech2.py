"""Translated 1D ``chebtech`` / ``chebtech2`` class assembly using IR-lowered kernels."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any, cast

import numpy as np
from numpy.typing import NDArray

import matlab_runtime_numpy as ml
from chebfun_target.translated.chebtech import clenshaw as _clenshaw_mod
from chebfun_target.translated.chebtech import cumsum as _cumsum_mod
from chebfun_target.translated.chebtech import diff as _diff_mod
from chebfun_target.translated.chebtech import minus as _minus_mod
from chebfun_target.translated.chebtech import plus as _plus_mod
from chebfun_target.translated.chebtech import prolong as _prolong_mod
from chebfun_target.translated.chebtech import sum as _sum_mod
from chebfun_target.translated.chebtech import times as _times_mod
from chebfun_target.translated.chebtech2 import alias as _alias_mod
from chebfun_target.translated.chebtech2 import angles as _angles_mod
from chebfun_target.translated.chebtech2 import bary as _bary_mod
from chebfun_target.translated.chebtech2 import barywts as _barywts_mod
from chebfun_target.translated.chebtech2 import chebpts as _chebpts_mod
from chebfun_target.translated.chebtech2 import coeffs2vals as _coeffs2vals_mod
from chebfun_target.translated.chebtech2 import quadwts as _quadwts_mod
from chebfun_target.translated.chebtech2 import vals2coeffs as _vals2coeffs_mod
from chebfun_target.translated.standardChop import standardChop as _standard_chop


class chebtech(ml.MatlabObject):
    """Base 1D Chebyshev technology backed by translated Chebfun kernels."""

    def __init__(self, coeffs: Any = None, *, ishappy: bool = True) -> None:
        self.coeffs: NDArray[Any] = ml.ml_empty() if coeffs is None else ml.ml_array(coeffs)
        self.ishappy: bool = ishappy

    @staticmethod
    def clenshaw(x: Any, c: Any) -> NDArray[Any]:
        return np.asarray(_clenshaw_mod.clenshaw(x, c))

    def isempty(self) -> bool:
        return self.coeffs.size == 0

    def length(self) -> int:
        return int(self.coeffs.shape[0])

    def size(self, dim: Any = None) -> Any:
        return ml.size(self.coeffs, dim)

    def vscale(self) -> NDArray[np.float64]:
        if self.isempty():
            return ml.ml_array(0.0)
        vals = self.coeffs2vals(self.coeffs)
        return np.asarray(ml.max(ml.abs(vals), None, 1), dtype=np.float64)

    @staticmethod
    def coeffs2vals(coeffs: Any) -> NDArray[Any]:
        return np.asarray(_coeffs2vals_mod.coeffs2vals(coeffs))

    @staticmethod
    def vals2coeffs(values: Any) -> NDArray[Any]:
        return np.asarray(_vals2coeffs_mod.vals2coeffs(values))

    def make(self, values_or_coeffs: Any = None, data: Any = None) -> chebtech2:
        if values_or_coeffs is None:
            return chebtech2()
        arr = ml.ml_array(values_or_coeffs)
        return chebtech2(coeffs=self.vals2coeffs(arr))

    def prolong(self, n_out: Any) -> chebtech:
        return cast(chebtech, _prolong_mod.prolong(self, n_out))

    def simplify(self, tol: float | None = None) -> chebtech:
        if self.isempty() or self.coeffs.shape[0] <= 1:
            return cast(chebtech, self.copy())
        eps_tol = ml.eps if tol is None else float(tol)
        # Chop each column with translated standardChop and retain the max cutoff
        cutoffs = [
            ml.ml_int(_standard_chop(self.coeffs[:, j : j + 1], eps_tol))
            for j in range(self.coeffs.shape[1])
        ]
        cutoff = max(cutoffs)
        out = cast(chebtech, self.copy())
        out.coeffs = out.coeffs[:cutoff, :].copy()
        return out

    def feval(self, x: Any) -> NDArray[Any]:
        x_arr = ml.ml_array(x)
        orig_shape = x_arr.shape
        x_col = x_arr.reshape((-1, 1), order="F")
        y = self.clenshaw(x_col, self.coeffs)
        if self.coeffs.shape[1] == 1 and orig_shape[0] == 1:
            return y.reshape(orig_shape, order="F")
        return y

    def diff(self, k: Any = 1, dim: Any = 1) -> chebtech:
        return cast(chebtech, _diff_mod.diff(self, k, dim))

    def get(self, prop: str) -> Any:
        key = str(prop).lower()
        if key == "lval":
            return self.feval(-1.0)
        if key == "rval":
            return self.feval(1.0)
        if key == "coeffs":
            return self.coeffs
        if key == "values":
            return self.coeffs2vals(self.coeffs)
        if key == "ishappy":
            return self.ishappy
        msg = f"Unknown chebtech property {prop!r}"
        raise AttributeError(msg)

    def cumsum(self, dim: Any = None) -> chebtech:
        if dim is None:
            return cast(chebtech, _cumsum_mod.cumsum(self))
        return cast(chebtech, _cumsum_mod.cumsum(self, dim))

    def chebcoeffs(self, n: Any = None) -> NDArray[Any]:
        if n is None:
            return self.coeffs.copy()
        return self.prolong(n).coeffs.copy()

    def roots(self) -> NDArray[np.float64]:
        """Real roots of a scalar ``chebtech`` in ``[-1, 1]`` via subdivision + colleague matrix."""
        if self.isempty():
            return np.empty((0, 1), dtype=np.float64)
        if not self.ishappy:
            msg = (
                "Cannot compute roots of an unresolved chebtech (did not converge; "
                "the function may have a pole or discontinuity inside the domain)."
            )
            raise ValueError(msg)
        c = np.asarray(self.coeffs[:, 0], dtype=np.float64)
        if not np.all(np.isfinite(c)):
            msg = "Cannot compute roots of a chebtech with non-finite coefficients."
            raise ValueError(msg)
        # Trim negligible trailing coefficients
        vscale = float(np.max(np.abs(c))) if c.size > 0 else 0.0
        if vscale == 0.0:
            return np.array([[0.0]], dtype=np.float64)
        nz = np.flatnonzero(np.abs(c) > 1e-15 * vscale)
        if nz.size == 0 or int(nz[-1]) == 0:
            return np.empty((0, 1), dtype=np.float64)
        c_trim = c[: int(nz[-1]) + 1]

        r = _roots_subdivide(c_trim, vscale=vscale, depth=0)
        if r.size == 0:
            return np.empty((0, 1), dtype=np.float64)

        # Two Newton polish steps using translated Clenshaw + diff
        df = self.diff(1)
        for _ in range(2):
            r_col = r.reshape((-1, 1))
            fv = np.asarray(self.feval(r_col), dtype=np.float64).reshape(-1)
            dfv = np.asarray(df.feval(r_col), dtype=np.float64).reshape(-1)
            safe = np.abs(dfv) > 1e-14 * vscale
            step = np.where(safe, fv / np.where(safe, dfv, 1.0), 0.0)
            r = np.clip(r - step, -1.0, 1.0)

        # Verify residual & deduplicate close roots
        r_sorted = np.sort(r)
        vals = np.abs(
            np.asarray(self.feval(r_sorted.reshape((-1, 1))), dtype=np.float64).reshape(-1)
        )
        r_sorted = r_sorted[vals <= 1e-6 * max(vscale, 1.0)]
        if r_sorted.size == 0:
            return np.empty((0, 1), dtype=np.float64)
        dedup = [float(r_sorted[0])]
        for val in r_sorted[1:]:
            if abs(float(val) - dedup[-1]) > 1e-9:
                dedup.append(float(val))
        return np.array(dedup, dtype=np.float64).reshape((-1, 1))

    def minandmax(self) -> Any:
        """Return global minimum and maximum values (and locations when ``nargout == 2``)."""
        if self.isempty():
            return ml.ml_return(ml.ml_empty(), ml.ml_empty())
        with ml.nargout_context(1):
            crit = self.diff(1).roots().reshape(-1)
            candidates = np.unique(np.concatenate([np.array([-1.0, 1.0]), crit]))
            vals = np.asarray(
                self.feval(candidates.reshape((-1, 1))), dtype=np.float64
            ).reshape(-1)
        i_min = int(np.argmin(vals))
        i_max = int(np.argmax(vals))
        out_vals = np.array([[vals[i_min]], [vals[i_max]]], dtype=np.float64)
        out_pos = np.array([[candidates[i_min]], [candidates[i_max]]], dtype=np.float64)
        return ml.ml_return(out_vals, out_pos)

    def sum(self, dim: Any = None) -> Any:
        if dim is None:
            return _sum_mod.sum(self)
        return _sum_mod.sum(self, dim)

    def __neg__(self) -> chebtech:
        out = cast(chebtech, self.copy())
        out.coeffs = -out.coeffs
        return out

    def __pos__(self) -> chebtech:
        return cast(chebtech, self.copy())

    def __add__(self, other: Any) -> Any:
        return _plus_mod.plus(self, other)

    def __radd__(self, other: Any) -> Any:
        return _plus_mod.plus(other, self)

    def __sub__(self, other: Any) -> Any:
        return _minus_mod.minus(self, other)

    def __rsub__(self, other: Any) -> Any:
        return _minus_mod.minus(other, self)

    def __mul__(self, other: Any) -> Any:
        return _times_mod.times(self, other)

    def __rmul__(self, other: Any) -> Any:
        return _times_mod.times(other, self)

    def __call__(self, x: Any) -> NDArray[Any]:
        return self.feval(x)


class chebtech2(chebtech):
    """2nd-kind Chebyshev interpolant on ``[-1, 1]`` using translated Chebfun kernels."""

    @staticmethod
    def chebpts(n: Any) -> Any:
        return _chebpts_mod.chebpts(n)

    @staticmethod
    def quadwts(n: Any) -> NDArray[Any]:
        return np.asarray(_quadwts_mod.quadwts(n))

    @staticmethod
    def barywts(n: Any) -> NDArray[Any]:
        return np.asarray(_barywts_mod.barywts(n))

    @staticmethod
    def angles(n: Any) -> NDArray[Any]:
        return np.asarray(_angles_mod.angles(n))

    @staticmethod
    def vals2coeffs(values: Any) -> NDArray[Any]:
        return np.asarray(_vals2coeffs_mod.vals2coeffs(values))

    @staticmethod
    def coeffs2vals(coeffs: Any) -> NDArray[Any]:
        return np.asarray(_coeffs2vals_mod.coeffs2vals(coeffs))

    @staticmethod
    def alias(coeffs: Any, m: Any) -> NDArray[Any]:
        return np.asarray(_alias_mod.alias(coeffs, m))

    @staticmethod
    def bary(x: Any, fvals: Any) -> NDArray[Any]:
        return np.asarray(_bary_mod.bary(x, fvals))

    def __init__(
        self,
        op: Any = None,
        *,
        coeffs: Any = None,
        tol: float | None = None,
        max_length: int = 65537,
        min_samples: int = 17,
    ) -> None:
        if coeffs is not None:
            super().__init__(coeffs=coeffs, ishappy=True)
            return

        if op is None:
            super().__init__(coeffs=None, ishappy=True)
            return

        if callable(op):
            built_coeffs, happy = self._adaptive_construct(
                op,
                tol=ml.eps if tol is None else float(tol),
                min_samples=min_samples,
                max_length=max_length,
            )
            super().__init__(coeffs=built_coeffs, ishappy=happy)
            return

        # Numeric values at 2nd-kind Chebyshev points
        vals = ml.ml_array(op)
        if vals.shape[0] == 1 and vals.shape[1] > 1:
            vals = vals.T
        super().__init__(coeffs=self.vals2coeffs(vals), ishappy=True)

    @classmethod
    def _adaptive_construct(
        cls,
        op: Callable[[NDArray[Any]], Any],
        *,
        tol: float,
        min_samples: int,
        max_length: int,
    ) -> tuple[NDArray[Any], bool]:
        """Adaptive degree-doubling construction on ``[-1, 1]`` using translated kernels."""
        n = min_samples
        while n <= max_length:
            x = cls.chebpts(n)
            raw_vals = op(x)
            vals = ml.ml_array(raw_vals)
            if vals.shape[0] == 1 and n > 1:
                # Constant function returned a scalar -> broadcast to (n, 1)
                vals = np.broadcast_to(vals, (n, vals.shape[1])).copy()
            if not np.all(np.isfinite(vals)):
                msg = (
                    "Function produced non-finite values (Inf/NaN) during Chebyshev "
                    "construction — it likely has a pole or singularity inside the domain. "
                    "(Single-piece smooth Chebfun does not yet support splitting or poles; "
                    "try narrowing the domain away from singularities.)"
                )
                raise ValueError(msg)
            coeffs = cls.vals2coeffs(vals)
            cutoffs = [
                ml.ml_int(_standard_chop(coeffs[:, j : j + 1], tol))
                for j in range(coeffs.shape[1])
            ]
            cutoff = max(cutoffs)
            if cutoff < n:
                return coeffs[:cutoff, :].copy(), True
            n = 2 * (n - 1) + 1

        return coeffs, False


_ROOTS_SPLIT_DEGREE = 50
_ROOTS_SPLIT_POINT = -0.004849834917525
_ROOTS_MAX_DEPTH = 24


def _roots_subdivide(
    c: NDArray[np.float64],
    *,
    vscale: float,
    depth: int,
) -> NDArray[np.float64]:
    """Chebfun-style recursive interval subdivision + colleague matrix rootfinder on ``[-1, 1]``."""
    nz = np.flatnonzero(np.abs(c) > 1e-15 * vscale)
    if nz.size == 0 or int(nz[-1]) == 0:
        return np.empty(0, dtype=np.float64)
    c_trim = c[: int(nz[-1]) + 1]
    deg = c_trim.size - 1

    if deg <= _ROOTS_SPLIT_DEGREE or depth >= _ROOTS_MAX_DEPTH:
        raw_roots = np.polynomial.chebyshev.chebroots(c_trim)
        imag_tol = 1e-7
        bound_tol = 1e-9
        real_mask = (
            (np.abs(raw_roots.imag) < imag_tol)
            & (raw_roots.real >= -1.0 - bound_tol)
            & (raw_roots.real <= 1.0 + bound_tol)
        )
        return np.clip(raw_roots[real_mask].real, -1.0, 1.0).astype(np.float64)

    # Split [-1, 1] into [-1, r_split] and [r_split, 1] (as in @chebtech/rootsunit.m)
    n_pts = c_trim.size
    t_grid = np.asarray(ml.ml_call_nargout(1, chebtech2.chebpts, n_pts), dtype=np.float64)
    c_col = c_trim.reshape((-1, 1))
    roots_parts: list[NDArray[np.float64]] = []
    for a_sub, b_sub in ((-1.0, _ROOTS_SPLIT_POINT), (_ROOTS_SPLIT_POINT, 1.0)):
        x_sub = 0.5 * (b_sub - a_sub) * t_grid + 0.5 * (a_sub + b_sub)
        v_sub = np.asarray(chebtech.clenshaw(x_sub, c_col), dtype=np.float64)
        c_sub_col = np.asarray(chebtech2.vals2coeffs(v_sub), dtype=np.float64)
        c_sub = c_sub_col[:, 0]
        # Trim subinterval coefficients using global scale so effective degree halves
        nz_sub = np.flatnonzero(np.abs(c_sub) > 1e-14 * vscale)
        if nz_sub.size == 0 or int(nz_sub[-1]) == 0:
            continue
        c_sub_trim = c_sub[: int(nz_sub[-1]) + 1]
        r_local = _roots_subdivide(c_sub_trim, vscale=vscale, depth=depth + 1)
        if r_local.size > 0:
            roots_parts.append(0.5 * (b_sub - a_sub) * r_local + 0.5 * (a_sub + b_sub))

    if not roots_parts:
        return np.empty(0, dtype=np.float64)
    return np.concatenate(roots_parts)
