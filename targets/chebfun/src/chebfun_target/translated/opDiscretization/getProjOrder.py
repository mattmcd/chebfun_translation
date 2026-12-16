"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@opDiscretization/getProjOrder.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def getProjOrder(L: Any = _UNSET) -> Any:
    projOrder = ml.ml_empty()
    if ml.ml_bool(ml.isa(L, 'opDiscretization')):
        L = ml.ml_getfield(L, 'source')
    if ml.ml_bool(ml.isa(L, 'linop')):
        projOrder = ml.ml_dispatch('getProjOrder', L)
    else:
        projOrder = 0
    return projOrder
