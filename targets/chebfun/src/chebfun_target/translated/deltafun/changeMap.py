"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@deltafun/changeMap.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def changeMap(f: Any = _UNSET, newdom: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    oldMapping = ml.ml_getfield(ml.ml_getfield(f, 'funPart'), 'mapping')
    f = ml.ml_setfield(f, 'funPart', ml.ml_dispatch('changeMap', ml.ml_getfield(f, 'funPart'), newdom))
    newMapping = ml.ml_getfield(ml.ml_getfield(f, 'funPart'), 'mapping')
    f = ml.ml_setfield(f, 'deltaLoc', ml.ml_get(ml.ml_getfield(newMapping, 'For', False), ml.ml_get(ml.ml_getfield(oldMapping, 'Inv', False), ml.ml_getfield(f, 'deltaLoc'))))
    return f
