"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebcolloc/getExpmDimAdjust.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def getExpmDimAdjust(disc: Any = _UNSET) -> Any:
    expmDimAdjust = ml.ml_empty()
    expmDimAdjust = ml.max(ml.ml_dispatch('getDiffOrder', ml.ml_getfield(disc, 'source')), 0)
    expmDimAdjust = ml.max(expmDimAdjust, ml.ml_empty(), 1)
    return expmDimAdjust
