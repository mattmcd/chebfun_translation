"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@opDiscretization/getDimAdjust.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def getDimAdjust(L: Any = _UNSET) -> Any:
    dimAdjust = ml.ml_empty()
    if ml.ml_bool(ml.ml_not(ml.isa(L, 'linop'))):
        dimAdjust = 0
    else:
        dimAdjust = ml.max(ml.ml_dispatch('getDiffOrder', L), ml.ml_empty(), 1)
        dimAdjust = ml.max(dimAdjust, 0)
        dimAdjust = ml.repmat(dimAdjust, ml.size(L, 1), 1)
    return dimAdjust
