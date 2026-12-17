"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@deltafun/flipud.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def flipud(f: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if ml.ml_bool(ml.isempty(f)):
        return f
    f = ml.ml_setfield(f, 'funPart', ml.flipud(ml.ml_getfield(f, 'funPart')))
    if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(f, 'deltaLoc')))):
        inverseMap = ml.ml_getfield(ml.ml_getfield(ml.ml_getfield(f, 'funPart'), 'mapping'), 'Inv')
        loc = ml.ml_get(inverseMap, ml.ml_getfield(f, 'deltaLoc'))
        loc = ml.fliplr(ml.ml_neg(loc))
        f = ml.ml_setfield(f, 'deltaMag', ml.fliplr(ml.ml_getfield(f, 'deltaMag')))
        forwardMap = ml.ml_getfield(ml.ml_getfield(ml.ml_getfield(f, 'funPart'), 'mapping'), 'For')
        f = ml.ml_setfield(f, 'deltaLoc', ml.ml_get(forwardMap, loc))
    return f
