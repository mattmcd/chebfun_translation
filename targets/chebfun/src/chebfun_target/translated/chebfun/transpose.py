"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/transpose.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def transpose(F: Any = _UNSET) -> Any:
    if F is not _UNSET:
        F = ml.ml_copy(F)
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(F))):
        _nested_tmp = ml.ml_setfield(ml.ml_get(F, k), 'isTransposed', ml.ml_not(ml.ml_getfield(ml.ml_get(F, k), 'isTransposed')))
        F = ml.ml_set_cow(F, _nested_tmp, k)
    return F
