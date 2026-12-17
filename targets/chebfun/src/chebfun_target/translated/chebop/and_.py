"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop/and.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def and_(N: Any = _UNSET, bc: Any = _UNSET) -> Any:
    if N is not _UNSET:
        N = ml.ml_copy(N)
    N = ml.ml_setfield(N, 'bc', bc)
    return N
