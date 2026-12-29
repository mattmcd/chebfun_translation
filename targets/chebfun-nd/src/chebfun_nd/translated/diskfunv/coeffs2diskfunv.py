"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfunv/coeffs2diskfunv.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')
diskfunv = LazySymbol('chebfun_nd.translated.diskfunv._class', 'diskfunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def coeffs2diskfunv(X: Any = _UNSET, Y: Any = _UNSET) -> Any:
    F = ml.ml_empty()
    U = diskfun.coeffs2diskfun(X)
    V = diskfun.coeffs2diskfun(Y)
    F = diskfunv(U, V)
    return F
