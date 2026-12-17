"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop/getBCType.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def getBCType(N: Any = _UNSET) -> Any:
    bcType = ml.ml_empty()
    if ml.ml_bool(ml.isempty(ml.ml_getfield(N, 'bc'))):
        bcType = 'bvp'
    elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.strcmpi(ml.ml_getfield(N, 'bc'), 'periodic')) and ml.ml_bool(ml.isempty(ml.ml_getfield(N, 'lbc'))))) and ml.ml_bool(ml.isempty(ml.ml_getfield(N, 'rbc'))))):
        bcType = 'periodic'
    else:
        bcType = 'general'
    return bcType
