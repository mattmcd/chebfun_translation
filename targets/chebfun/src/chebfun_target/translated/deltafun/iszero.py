"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@deltafun/iszero.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def iszero(f: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        out = 1
        return out
    if ml.ml_bool(ml.ml_not(ml.ml_dispatch('iszero', ml.ml_getfield(f, 'funPart')))):
        out = 0
        return out
    if ml.ml_bool((ml.ml_bool(ml.isempty(ml.ml_getfield(f, 'deltaLoc'))) or ml.ml_bool(ml.isempty(ml.ml_getfield(f, 'deltaMag'))))):
        out = 1
        return out
    pref = chebfunpref()
    deltaTol = ml.ml_getfield(ml.ml_getfield(pref, 'deltaPrefs'), 'deltaTol')
    if ml.ml_bool(ml.ml_lt(ml.max(ml.abs(ml.ml_get(ml.ml_getfield(f, 'deltaMag', False), ml.ML_COLON))), deltaTol)):
        out = 1
    else:
        out = 0
    return out
