"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/normalizePivots.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def normalizePivots(F: Any = _UNSET) -> Any:
    if F is not _UNSET:
        F = ml.ml_copy(F)
    F = ml.ml_dispatch('normalizeRowsAndCols', F)
    d = ml.ml_transpose(ml.ml_get(ml.ml_getfield(F, 'pivotValues', False), ml.ML_COLON))
    s = ml.sign(d)
    sqrtp = ml.sqrt(ml.abs(d))
    F = ml.ml_setfield(F, 'cols', ml.ml_rdivide(ml.ml_getfield(F, 'cols'), ml.ml_times(s, sqrtp)))
    F = ml.ml_setfield(F, 'rows', ml.ml_rdivide(ml.ml_getfield(F, 'rows'), sqrtp))
    F = ml.ml_setfield(F, 'pivotValues', ml.ones(1, ml.length(d)))
    return F
