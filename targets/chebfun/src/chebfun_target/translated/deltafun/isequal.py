"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@deltafun/isequal.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def isequal(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    pref = chebfunpref()
    proximityTol = ml.ml_getfield(ml.ml_getfield(pref, 'deltaPrefs'), 'proximityTol')
    deltaTol = ml.ml_getfield(ml.ml_getfield(pref, 'deltaPrefs'), 'deltaTol')
    out = 1
    if ml.ml_bool((ml.ml_bool(ml.isempty(f)) and ml.ml_bool(ml.isempty(g)))):
        out = 1
        return out
    elif ml.ml_bool(ml.xor(ml.isempty(f), ml.isempty(g))):
        out = 0
        return out
    if ml.ml_bool(ml.ml_not(ml.isequal(ml.ml_getfield(f, 'funPart'), ml.ml_getfield(g, 'funPart')))):
        out = 0
        return out
    f = ml.ml_dispatch('simplifyDeltas', f)
    g = ml.ml_dispatch('simplifyDeltas', g)
    if ml.ml_bool(ml.any(ml.ml_ne(ml.size(ml.ml_getfield(f, 'deltaLoc')), ml.size(ml.ml_getfield(g, 'deltaLoc'))))):
        out = 0
        return out
    if ml.ml_bool(ml.any(ml.ml_gt(ml.abs(ml.ml_sub(ml.ml_getfield(f, 'deltaLoc'), ml.ml_getfield(g, 'deltaLoc'))), proximityTol))):
        out = 0
        return out
    if ml.ml_bool(ml.any(ml.ml_ne(ml.size(ml.ml_getfield(f, 'deltaMag')), ml.size(ml.ml_getfield(g, 'deltaMag'))))):
        out = 0
        return out
    if ml.ml_bool(ml.any(ml.ml_gt(ml.abs(ml.ml_sub(ml.ml_getfield(f, 'deltaMag'), ml.ml_getfield(g, 'deltaMag'))), deltaTol))):
        out = 0
        return out
    return out
