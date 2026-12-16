"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/xor.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def xor(F: Any = _UNSET, G: Any = _UNSET) -> Any:
    H = ml.ml_empty()
    H = ml.ml_and(ml.ml_or(F, G), ml.ml_not(ml.ml_and(F, G)))
    return H
