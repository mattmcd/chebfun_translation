"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/ceil.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def ceil(f: Any = _UNSET) -> Any:
    g = ml.ml_empty()
    if ml.ml_bool(ml.ml_not(ml.isfinite(f))):
        ml.error('CHEBFUN:CHEBFUN:ceil:inf', 'Ceil is not defined for functions which diverge to infinity.')
    g = ml.ml_neg(ml.floor(ml.ml_neg(f)))
    return g
