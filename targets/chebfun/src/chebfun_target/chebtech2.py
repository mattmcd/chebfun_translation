"""Translated 1D ``chebtech`` / ``chebtech2`` class assembly using IR-lowered kernels."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any, cast

import numpy as np
from numpy.typing import NDArray

import matlab_runtime_numpy as ml
from chebfun_target.translated.chebtech import clenshaw as _clenshaw_mod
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
