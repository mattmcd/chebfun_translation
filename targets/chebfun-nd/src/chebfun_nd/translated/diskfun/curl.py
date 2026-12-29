"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfun/curl.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
diskfunv = LazySymbol('chebfun_nd.translated.diskfunv._class', 'diskfunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def curl(f: Any = _UNSET) -> Any:
    G = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        G = diskfunv()
        return G
    G = diskfunv(ml.diff(f, 2), ml.ml_neg(ml.diff(f, 1)))
    return G
