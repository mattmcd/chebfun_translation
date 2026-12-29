"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spinop/getPreference.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spinpref = LazySymbol('chebfun_nd.translated.spinpref._class', 'spinpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def getPreference(_unused_0: Any = _UNSET) -> Any:
    pref = ml.ml_empty()
    pref = spinpref()
    return pref
