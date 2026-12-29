"""Optional translated multidimensional Chebfun package (2D, Geometry, 3D, Spin PDEs)."""

from __future__ import annotations

from typing import Any

from chebfun_nd._version import __version__
from chebfun_nd.api import (
    ND_CLASS_NAMES,
    ND_ROOT_FUNCTIONS,
    available_nd_classes,
    has_nd_translated,
    resolve_nd_symbol,
)


def __getattr__(name: str) -> Any:
    if name in ND_CLASS_NAMES or name in ND_ROOT_FUNCTIONS:
        val = resolve_nd_symbol(name)
        globals()[name] = val
        return val
    msg = f"module {__name__!r} has no attribute {name!r}"
    raise AttributeError(msg)


__all__ = [
    "ND_CLASS_NAMES",
    "ND_ROOT_FUNCTIONS",
    "__version__",
    "available_nd_classes",
    "has_nd_translated",
    "resolve_nd_symbol",
]
