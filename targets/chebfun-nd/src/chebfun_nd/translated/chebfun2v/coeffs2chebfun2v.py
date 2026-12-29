"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2v/coeffs2chebfun2v.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfun2v = LazySymbol('chebfun_nd.translated.chebfun2v._class', 'chebfun2v')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def coeffs2chebfun2v(X: Any = _UNSET, Y: Any = _UNSET) -> Any:
    F = ml.ml_empty()
    U = chebfun2(X, 'coeffs')
    V = chebfun2(Y, 'coeffs')
    F = chebfun2v(U, V)
    return F
