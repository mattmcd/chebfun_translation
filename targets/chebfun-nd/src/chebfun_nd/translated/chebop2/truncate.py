"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop2/truncate.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def truncate(a: Any = _UNSET, tol: Any = _UNSET) -> Any:
    if a is not _UNSET:
        a = ml.ml_copy(a)
    factor = 2
    while ml.ml_bool(1):
        cut = ml.floor(ml.ml_mtimes(ml.length(a), ml.ml_sub(1, ml.ml_mrdivide(1, factor))))
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(cut, 1)) or ml.ml_bool(ml.ml_le(ml.length(a), 1)))):
            break
        if ml.ml_bool(ml.ml_lt(ml.max(ml.abs(ml.ml_get(a, ml.ml_colon(cut, ml.ml_end(a, 0, 1))))), tol)):
            a = ml.ml_get(a, ml.ml_colon(1, cut))
        else:
            factor = ml.ml_mtimes(factor, 2)
        if ml.ml_bool(ml.ml_gt(factor, 16)):
            break
    if ml.ml_bool(ml.ml_le(ml.length(a), 1)):
        return a
    while ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_get(a, ml.ml_end(a, 0, 1))), tol)):
        a = ml.ml_set_cow(a, ml.ml_empty(), ml.ml_end(a, 0, 1))
    return a
