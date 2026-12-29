"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spinop3/getPreference.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spinpref3 = LazySymbol('chebfun_nd.translated.spinpref3._class', 'spinpref3')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def getPreference(_unused_0: Any = _UNSET) -> Any:
    pref = ml.ml_empty()
    pref = spinpref3()
    return pref
