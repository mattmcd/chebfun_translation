"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/isSubset.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def isSubset(A: Any = _UNSET, B: Any = _UNSET, tol: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    if ml.ml_bool(ml.isempty(A)):
        out = 1
        return out
    if ml.ml_bool(ml.ml_ne(ml.length(A), ml.length(B))):
        ml.error('CHEBFUN:isSubset:size', 'Domains must have the same number of entries.')
    if ml.ml_bool((ml.ml_bool(ml.ml_lt(ml.ml_get(A, 1), ml.ml_sub(ml.ml_get(B, 1), tol))) or ml.ml_bool(ml.ml_lt(ml.ml_add(ml.ml_get(B, 2), tol), ml.ml_get(A, 2))))):
        out = 0
        return out
    else:
        out = isSubset(ml.ml_get(A, ml.ml_colon(3, ml.ml_end(A, 0, 1))), ml.ml_get(B, ml.ml_colon(3, ml.ml_end(B, 0, 1))), tol)
    return out
