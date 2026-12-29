"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefunv/coeffs2spherefunv.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')
spherefunv = LazySymbol('chebfun_nd.translated.spherefunv._class', 'spherefunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def coeffs2spherefunv(X: Any = _UNSET, Y: Any = _UNSET, Z: Any = _UNSET) -> Any:
    F = ml.ml_empty()
    U = spherefun.coeffs2spherefun(X)
    V = spherefun.coeffs2spherefun(Y)
    W = spherefun.coeffs2spherefun(Z)
    F = spherefunv(U, V, W)
    return F
