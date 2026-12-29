"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spinopsphere/getVals2CoeffsTransform.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def getVals2CoeffsTransform(_unused_0: Any = _UNSET) -> Any:
    F = ml.ml_empty()
    F = ml.ml_anon((lambda u: ml.reshape(ml.ml_transpose(trigtech.vals2coeffs(ml.ml_transpose(trigtech.vals2coeffs(u)))), ml.ml_mpower(ml.length(u), 2), 1)), "@(u)reshape(trigtech.vals2coeffs(trigtech.vals2coeffs(u).').',length(u)^2,1)")
    return F
