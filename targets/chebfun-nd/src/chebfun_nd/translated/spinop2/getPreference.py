"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spinop2/getPreference.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spinpref2 = LazySymbol('chebfun_nd.translated.spinpref2._class', 'spinpref2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def getPreference(_unused_0: Any = _UNSET) -> Any:
    pref = ml.ml_empty()
    pref = spinpref2()
    return pref
