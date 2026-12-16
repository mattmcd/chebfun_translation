"""Thin SymPy/MATLAB-like Python facade on top of translated Chebfun classes.

Example::

    import chebfun_target as cb

    x = cb.var("x", [0, 1])
    f = cb.sin(5 * x) + x**2
    df = cb.diff(f)
    area = cb.sum(f)
    r = cb.roots(f)

    L = cb.chebop(lambda u: cb.diff(u, 2) - u, [0, 1], lbc=1.0, rbc=0.0)
    u = L.solve(0.0)
"""

from __future__ import annotations

from typing import Any

from numpy.typing import NDArray

import matlab_runtime_numpy as ml
from chebfun_target.chebfun import Chebfun, chebfun
from chebfun_target.chebop import Chebop, chebop


def var(
    name: str = "x",
    domain: tuple[float, float] | list[float] | NDArray[Any] = (-1.0, 1.0),
) -> Chebfun:
    """Create the identity Chebfun variable (e.g. ``x = cb.var('x', [0, 1])``)."""
    _ = name  # Reserved for future symbolic/display labels
    return Chebfun("x", domain)


def diff(f: Any, k: int = 1) -> Any:
    return ml.diff(f, k)


def cumsum(f: Any) -> Any:
    return ml.cumsum(f)


def sum(f: Any) -> Any:
    return ml.sum(f)


def roots(f: Any, *args: Any) -> Any:
    return ml.roots(f, *args)


def minandmax(f: Any, *args: Any) -> Any:
    return ml.minandmax(f, *args)


def norm(f: Any, p: Any = 2) -> Any:
    return ml.norm(f, p)


def sin(x: Any) -> Any:
    return ml.sin(x)


def cos(x: Any) -> Any:
    return ml.cos(x)


def tan(x: Any) -> Any:
    return ml.tan(x)


def exp(x: Any) -> Any:
    return ml.exp(x)


def log(x: Any) -> Any:
    return ml.log(x)


def sqrt(x: Any) -> Any:
    return ml.sqrt(x)


def abs(x: Any) -> Any:
    return ml.abs(x)


def sinh(x: Any) -> Any:
    return ml.sinh(x)


def cosh(x: Any) -> Any:
    return ml.cosh(x)


def tanh(x: Any) -> Any:
    return ml.tanh(x)


__all__ = [
    "Chebfun",
    "Chebop",
    "abs",
    "chebfun",
    "chebop",
    "cos",
    "cosh",
    "cumsum",
    "diff",
    "exp",
    "log",
    "minandmax",
    "norm",
    "roots",
    "sin",
    "sinh",
    "sqrt",
    "sum",
    "tan",
    "tanh",
    "var",
]
