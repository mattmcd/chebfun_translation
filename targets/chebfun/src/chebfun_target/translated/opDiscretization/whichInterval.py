"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@opDiscretization/whichInterval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def whichInterval(disc: Any = _UNSET, location: Any = _UNSET, direction: Any = _UNSET) -> Any:
    intNum = ml.ml_empty()
    numIntervals = ml.length(ml.ml_getfield(disc, 'domain'))
    if ml.ml_bool(ml.ml_eq(numIntervals, 2)):
        intNum = 1
        return intNum
    intNum = ml.find(ml.ml_ge(location, ml.ml_getfield(disc, 'domain')), 1, 'last')
    if ml.ml_bool(ml.ml_eq(intNum, numIntervals)):
        if ml.ml_bool(ml.ml_gt(direction, 0)):
            ml.error('CHEBFUN:OPDISCRETIZATION:whichInterval:undefined', 'Evaluation direction is undefined at the location.')
        direction = ml.ml_neg(1)
    len_ = ml.ml_sub(ml.ml_get(ml.ml_getfield(disc, 'domain', False), ml.ml_end(ml.ml_getfield(disc, 'domain', False), 0, 1)), ml.ml_get(ml.ml_getfield(disc, 'domain', False), 1))
    if ml.ml_bool((ml.ml_bool(ml.ml_lt(direction, 0)) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(location, ml.ml_get(ml.ml_getfield(disc, 'domain', False), intNum))), ml.ml_mtimes(ml.ml_mtimes(10, ml.eps), len_))))):
        intNum = ml.ml_sub(intNum, 1)
    return intNum
