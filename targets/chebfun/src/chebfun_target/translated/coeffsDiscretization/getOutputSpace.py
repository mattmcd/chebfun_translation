"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@coeffsDiscretization/getOutputSpace.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def getOutputSpace(source: Any = _UNSET) -> Any:
    outputSpace = ml.ml_empty()
    if ml.ml_bool(ml.isa(source, 'chebmatrix')):
        diffOrders = ml.ml_dispatch('getDiffOrder', source)
    else:
        diffOrders = ml.ml_getfield(source, 'diffOrder')
    outputSpace = ml.max(ml.ml_sub(ml.max(diffOrders, ml.ml_empty(), 2), 1), ml.ml_neg(1))
    return outputSpace
