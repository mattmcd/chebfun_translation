"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/prolong.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def prolong(f: Any = _UNSET, nOut: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    nIn = ml.size(ml.ml_getfield(f, 'coeffs'), 1)
    nDiff = ml.ml_sub(nOut, nIn)
    if ml.ml_bool(ml.ml_eq(nDiff, 0)):
        return f
    if ml.ml_bool(ml.ml_gt(nDiff, 0)):
        m = ml.size(ml.ml_getfield(f, 'coeffs'), 2)
        f = ml.ml_setfield(f, 'coeffs', ml.ml_vertcat(ml.ml_getfield(f, 'coeffs'), ml.zeros(nDiff, m)))
        return f
    if ml.ml_bool(ml.ml_lt(nDiff, 0)):
        m = ml.max(nOut, 0)
        f = ml.ml_setfield(f, 'coeffs', ml.ml_get(ml.ml_getfield(f, 'coeffs', False), ml.ml_colon(1, m), ml.ML_COLON))
        return f
    return f
