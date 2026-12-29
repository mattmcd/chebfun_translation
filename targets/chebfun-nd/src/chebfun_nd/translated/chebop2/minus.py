"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop2/minus.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def minus(N1: Any = _UNSET, N2: Any = _UNSET) -> Any:
    N = ml.ml_empty()
    N = ml.ml_add(N1, ml.ml_neg(N2))
    return N
