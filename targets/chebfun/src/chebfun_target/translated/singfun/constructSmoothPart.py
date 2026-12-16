"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@singfun/constructSmoothPart.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
smoothfun = LazySymbol('chebfun_target.translated.smoothfun._class', 'smoothfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def constructSmoothPart(op: Any = _UNSET, data: Any = _UNSET, pref: Any = _UNSET) -> Any:
    s = ml.ml_empty()
    if ml.ml_bool(ml.isempty(pref)):
        pref = chebfunpref()
    s = smoothfun.constructor(op, data, pref)
    return s
