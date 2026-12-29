"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/ctranspose.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def ctranspose(F: Any = _UNSET) -> Any:
    if F is not _UNSET:
        F = ml.ml_copy(F)
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(F))):
        F = ml.ml_set_cow(F, ml.ml_transpose(ml.conj(ml.ml_get(F, k))), k)
    return F
