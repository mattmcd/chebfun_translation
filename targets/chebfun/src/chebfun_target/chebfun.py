"""1D ``Chebfun`` vertical slice on arbitrary finite intervals ``[a, b]``."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any, cast

import numpy as np
from numpy.typing import NDArray

import matlab_runtime_numpy as ml
from chebfun_target.chebtech2 import chebtech, chebtech2


class Chebfun(ml.MatlabObject):
    """Single-piece 1D smooth Chebfun on ``[a, b]`` backed by translated ``chebtech2`` kernels."""

    def __init__(
        self,
        op: Any = None,
        domain: tuple[float, float] | list[float] | NDArray[Any] = (-1.0, 1.0),
        *,
        tech: chebtech | None = None,
        tol: float | None = None,
    ) -> None:
        dom_arr = np.asarray(domain, dtype=np.float64).ravel()
        if dom_arr.size != 2 or dom_arr[0] >= dom_arr[1]:
            msg = f"Expected strictly increasing 2-point domain [a, b], got {domain!r}"
            raise ValueError(msg)
        self.domain: tuple[float, float] = (float(dom_arr[0]), float(dom_arr[1]))
        self.tech: chebtech

        if tech is not None:
            self.tech = tech
            return

        if op is None:
            self.tech = chebtech2()
            return

        if isinstance(op, Chebfun):
            self.domain = op.domain
            self.tech = op.tech.copy()
            return

        a, b = self.domain
        if callable(op):
            def mapped(t: NDArray[Any]) -> Any:
                x_phys = 0.5 * (b - a) * t + 0.5 * (a + b)
                return op(x_phys)

            self.tech = chebtech2(mapped, tol=tol)
            return

        # Constant or discrete values at Chebyshev points on [a, b]
        self.tech = chebtech2(op, tol=tol)

    @property
    def coeffs(self) -> NDArray[Any]:
        return self.tech.coeffs

    @property
    def ishappy(self) -> bool:
        return self.tech.ishappy

    def length(self) -> int:
        return self.tech.length()

    def isempty(self) -> bool:
        return self.tech.isempty()

    def vscale(self) -> NDArray[np.float64]:
        return self.tech.vscale()

    def _to_unit(self, x: Any) -> NDArray[Any]:
        a, b = self.domain
        return (2.0 * ml.ml_array(x) - (a + b)) / (b - a)

    def feval(self, x: Any) -> NDArray[Any]:
        return self.tech.feval(self._to_unit(x))

    def __call__(self, x: Any) -> NDArray[Any]:
        return self.feval(x)

    def _check_same_domain(self, other: Chebfun) -> None:
        if not np.allclose(self.domain, other.domain, rtol=1e-14, atol=1e-14):
            msg = f"Domain mismatch: {self.domain} vs {other.domain}"
            raise ValueError(msg)

    def __neg__(self) -> Chebfun:
        return Chebfun(domain=self.domain, tech=-self.tech)

    def __pos__(self) -> Chebfun:
        return Chebfun(domain=self.domain, tech=+self.tech)

    def __add__(self, other: Any) -> Chebfun:
        if isinstance(other, Chebfun):
            self._check_same_domain(other)
            return Chebfun(domain=self.domain, tech=self.tech + other.tech)
        return Chebfun(domain=self.domain, tech=self.tech + other)

    def __radd__(self, other: Any) -> Chebfun:
        return Chebfun(domain=self.domain, tech=other + self.tech)

    def __sub__(self, other: Any) -> Chebfun:
        if isinstance(other, Chebfun):
            self._check_same_domain(other)
            return Chebfun(domain=self.domain, tech=self.tech - other.tech)
        return Chebfun(domain=self.domain, tech=self.tech - other)

    def __rsub__(self, other: Any) -> Chebfun:
        return Chebfun(domain=self.domain, tech=other - self.tech)

    def __mul__(self, other: Any) -> Chebfun:
        if isinstance(other, Chebfun):
            self._check_same_domain(other)
            return Chebfun(domain=self.domain, tech=self.tech * other.tech)
        return Chebfun(domain=self.domain, tech=self.tech * other)

    def __rmul__(self, other: Any) -> Chebfun:
        return Chebfun(domain=self.domain, tech=other * self.tech)

    def diff(self, k: int = 1) -> Chebfun:
        if k == 0:
            return cast(Chebfun, self.copy())
        a, b = self.domain
        scale = (2.0 / (b - a)) ** k
        dtech = self.tech.diff(k)
        dtech.coeffs = dtech.coeffs * scale
        return Chebfun(domain=self.domain, tech=dtech)

    def sum(self) -> NDArray[Any]:
        a, b = self.domain
        return np.asarray(self.tech.sum() * (0.5 * (b - a)))


def chebfun(
    op: Callable[[NDArray[Any]], Any] | Any = None,
    domain: tuple[float, float] | list[float] | NDArray[Any] = (-1.0, 1.0),
    *,
    tol: float | None = None,
) -> Chebfun:
    """Construct a 1D ``Chebfun`` on *domain* (default ``[-1, 1]``)."""
    return Chebfun(op, domain, tol=tol)
