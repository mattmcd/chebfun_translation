"""Declarative External Mathematical DSL nodes inspired by DCP and *Exploring ODEs*."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from typing import Any, Literal

import numpy as np

from chebfun_target import Chebfun

type CoeffSpec = float | int | Any | Callable[[Any], Any]


@dataclass(frozen=True, slots=True)
class Domain:
    """Closed 1D interval ``[a, b]``."""

    a: float = -1.0
    b: float = 1.0

    def __post_init__(self) -> None:
        if self.a >= self.b:
            msg = f"Domain requires a < b, got [{self.a}, {self.b}]"
            raise ValueError(msg)

    @property
    def bounds(self) -> tuple[float, float]:
        return (float(self.a), float(self.b))

    @property
    def length(self) -> float:
        return float(self.b - self.a)


@dataclass(frozen=True, slots=True)
class ChebFun:
    """High-level declarative 1D function on a ``Domain``."""

    func: CoeffSpec
    domain: Domain = Domain(-1.0, 1.0)
    name: str = "f"

    def to_numpy_chebfun(self, *, tol: float | None = None) -> Chebfun:
        """Lift this declarative function onto the translated NumPy ``Chebfun`` kernel."""
        if callable(self.func):
            return Chebfun(self.func, self.domain.bounds, tol=tol)
        const = float(self.func)
        return Chebfun(lambda x: np.full_like(x, const, dtype=np.float64), self.domain.bounds)


@dataclass(frozen=True, slots=True)
class DiffTerm:
    """Single term ``coeff(x) * d^order / dx^order`` in a linear differential operator."""

    order: int
    coeff: CoeffSpec = 1.0

    def __post_init__(self) -> None:
        if self.order < 0:
            msg = f"Derivative order must be non-negative, got {self.order}"
            raise ValueError(msg)


@dataclass(frozen=True, slots=True)
class DiffOp:
    """Declarative linear differential operator ``sum_k c_k(x) (d/dx)^k`` on a ``Domain``."""

    domain: Domain
    terms: tuple[DiffTerm, ...] = ()

    @classmethod
    def derivative(cls, domain: Domain, order: int = 1, coeff: CoeffSpec = 1.0) -> DiffOp:
        return cls(domain=domain, terms=(DiffTerm(order=order, coeff=coeff),))

    @classmethod
    def identity(cls, domain: Domain, coeff: CoeffSpec = 1.0) -> DiffOp:
        return cls(domain=domain, terms=(DiffTerm(order=0, coeff=coeff),))

    @property
    def max_order(self) -> int:
        return max((t.order for t in self.terms), default=0)

    def __pow__(self, power: int) -> DiffOp:
        if len(self.terms) != 1 or self.terms[0].coeff != 1.0:
            msg = "Power syntax `D**k` is only supported on unit derivative operators"
            raise ValueError(msg)
        return DiffOp(
            domain=self.domain,
            terms=(DiffTerm(order=self.terms[0].order * int(power), coeff=1.0),),
        )

    def __mul__(self, scale: CoeffSpec) -> DiffOp:
        return self._scale(scale)

    def __rmul__(self, scale: CoeffSpec) -> DiffOp:
        return self._scale(scale)

    def _scale(self, scale: CoeffSpec) -> DiffOp:
        scaled_terms: list[DiffTerm] = []
        for term in self.terms:
            if callable(scale) or callable(term.coeff):
                c_fn = term.coeff
                s_fn = scale

                def _combined(x: Any, _s: Any = s_fn, _c: Any = c_fn) -> Any:
                    sv = _s(x) if callable(_s) else _s
                    cv = _c(x) if callable(_c) else _c
                    return sv * cv

                scaled_terms.append(DiffTerm(order=term.order, coeff=_combined))
            else:
                scaled_terms.append(DiffTerm(order=term.order, coeff=scale * term.coeff))
        return DiffOp(domain=self.domain, terms=tuple(scaled_terms))

    def __neg__(self) -> DiffOp:
        return self._scale(-1.0)

    def __add__(self, other: DiffOp | CoeffSpec) -> DiffOp:
        if isinstance(other, DiffOp):
            if other.domain != self.domain:
                msg = f"Operator domain mismatch: {self.domain} vs {other.domain}"
                raise ValueError(msg)
            return DiffOp(domain=self.domain, terms=(*self.terms, *other.terms))
        return DiffOp(domain=self.domain, terms=(*self.terms, DiffTerm(order=0, coeff=other)))

    def __radd__(self, other: CoeffSpec) -> DiffOp:
        return DiffOp(domain=self.domain, terms=(DiffTerm(order=0, coeff=other), *self.terms))

    def __sub__(self, other: DiffOp | CoeffSpec) -> DiffOp:
        if isinstance(other, DiffOp):
            return self + (-other)
        if callable(other):
            return self + (lambda x, _o=other: -_o(x))
        return self + (-other)


def D(domain: Domain) -> DiffOp:
    """Shorthand constructor for the first-derivative operator ``d/dx`` on *domain*."""
    return DiffOp.derivative(domain, order=1)


@dataclass(frozen=True, slots=True)
class BoundaryCondition:
    """Declarative boundary condition ``alpha * u(x_bc) + beta * u'(x_bc) = value``."""

    at: Literal["left", "right"] | float
    kind: Literal["dirichlet", "neumann", "robin"]
    value: Any = 0.0
    alpha: Any = 1.0
    beta: Any = 0.0

    @classmethod
    def dirichlet(cls, at: Literal["left", "right"] | float, value: Any = 0.0) -> BoundaryCondition:
        return cls(at=at, kind="dirichlet", value=value, alpha=1.0, beta=0.0)

    @classmethod
    def neumann(cls, at: Literal["left", "right"] | float, value: Any = 0.0) -> BoundaryCondition:
        return cls(at=at, kind="neumann", value=value, alpha=0.0, beta=1.0)

    @classmethod
    def robin(
        cls,
        at: Literal["left", "right"] | float,
        *,
        alpha: Any,
        beta: Any,
        value: Any = 0.0,
    ) -> BoundaryCondition:
        return cls(at=at, kind="robin", value=value, alpha=alpha, beta=beta)


@dataclass(frozen=True, slots=True)
class ODEProblem:
    """Declarative 1D linear boundary-value ODE problem ``L[u] = rhs`` subject to ``bcs``."""

    domain: Domain
    operator: DiffOp
    rhs: CoeffSpec
    bcs: tuple[BoundaryCondition, ...]
    name: str = "ode"


@dataclass(frozen=True, slots=True)
class NonlinearODEProblem:
    """Declarative 1D nonlinear BVP ``residual(x, u, du, d2u, xp) = 0`` subject to ``bcs``.

    ``residual`` receives 1D nodal vectors ``(x, u, du, d2u, xp)`` (or 4-arg ``(x, u, du, d2u)``)
    where ``xp`` is the active Array-API module (``numpy`` or ``jax.numpy``).
    """

    domain: Domain
    residual: Callable[..., Any]
    bcs: tuple[BoundaryCondition, ...]
    init: CoeffSpec = 0.0
    max_order: int = 2
    name: str = "nonlinear_ode"


@dataclass(frozen=True, slots=True)
class EigenvalueProblem:
    """Declarative 1D differential eigenvalue problem ``L[u] = lambda * B[u]`` with ``bcs``."""

    domain: Domain
    operator: DiffOp
    bcs: tuple[BoundaryCondition, ...]
    rhs_operator: DiffOp | None = None
    k: int = 6
    which: Literal["SM", "SR", "LR"] = "SM"
    name: str = "eigenvalue_ode"
