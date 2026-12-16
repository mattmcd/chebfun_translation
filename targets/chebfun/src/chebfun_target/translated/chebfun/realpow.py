"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/realpow.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def realpow(X: Any = _UNSET, Y: Any = _UNSET) -> Any:
    Z = ml.ml_empty()
    Z = ml.ml_power(X, Y)
    if ml.ml_bool(ml.ml_not(ml.isreal(Z))):
        ml.error('CHEBFUN:CHEBFUN:realpow:complexRes', 'REALPOW produced complex result.')
    return Z
