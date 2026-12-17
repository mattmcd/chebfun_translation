"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@deltafun/mrdivide.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mrdivide(A: Any = _UNSET, B: Any = _UNSET) -> Any:
    X = ml.ml_empty()
    X = ml.ml_rdivide(A, B)
    return X
