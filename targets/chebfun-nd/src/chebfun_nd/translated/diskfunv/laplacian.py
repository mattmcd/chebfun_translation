"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfunv/laplacian.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
diskfunv = LazySymbol('chebfun_nd.translated.diskfunv._class', 'diskfunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def laplacian(F: Any = _UNSET) -> Any:
    L = ml.ml_empty()
    if ml.ml_bool(ml.isempty(F)):
        L = diskfunv()
        return L
    L = ml.ml_add(ml.diff(F, 1, 2), ml.diff(F, 2, 2))
    return L
