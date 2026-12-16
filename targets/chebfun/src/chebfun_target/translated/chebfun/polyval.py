"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/polyval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def polyval(p: Any = _UNSET, x: Any = _UNSET) -> Any:
    y = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.size(p, 2), 1)) and ml.ml_bool(ml.ml_gt(ml.ml_dispatch('numColumns', x), 1)))):
        ml.error('CHEBFUN:CHEBFUN:polyval:dimMismatch', 'Input P must be a column vector or X must be a scalar-valued CHEBFUN.')
    elif ml.ml_bool(ml.ml_not(ml.isnumeric(p))):
        ml.error('CHEBFUN:CHEBFUN:polyval:firstArg', 'First input argument must be a vector or a matrix.')
    isTrans = ml.get(x, 'isTransposed')
    if ml.ml_bool(isTrans):
        x = ml.ml_transpose(x)
    x = ml.repmat(x, 1, ml.size(p, 2))
    y = ml.ml_add(ml.ml_mtimes(0, x), ml.ml_get(p, 1, ml.ML_COLON))
    for j in ml.ml_iter(ml.ml_colon(2, ml.size(p, 1))):
        y = ml.ml_add(ml.ml_times(y, x), ml.ml_get(p, j, ml.ML_COLON))
    if ml.ml_bool(isTrans):
        y = ml.ml_transpose(y)
    return y
