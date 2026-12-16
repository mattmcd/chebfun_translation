"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/mod.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mod(x: Any = _UNSET, y: Any = _UNSET) -> Any:
    h = ml.ml_empty()
    n = ml.floor(ml.ml_rdivide(x, y))
    h = ml.ml_sub(x, ml.ml_times(n, y))
    return h
