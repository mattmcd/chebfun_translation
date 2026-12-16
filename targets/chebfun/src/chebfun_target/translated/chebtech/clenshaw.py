"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/clenshaw.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def clenshaw(x: Any = _UNSET, c: Any = _UNSET) -> Any:
    y = ml.ml_empty()
    if ml.ml_bool(ml.ml_gt(ml.size(x, 2), 1)):
        ml.warning('CHEBFUN:CHEBTECH:clenshaw:xDim', 'Evaluation points should be a column vector.')
        x = ml.ml_get(x, ml.ML_COLON)
    if ml.ml_bool(ml.ml_eq(ml.size(c, 2), 1)):
        y = clenshaw_scl(x, c)
    else:
        y = clenshaw_vec(x, c)
    return y

def clenshaw_scl(x: Any = _UNSET, c: Any = _UNSET) -> Any:
    y = ml.ml_empty()
    bk1 = ml.ml_mtimes(0, x)
    bk2 = bk1
    x = ml.ml_mtimes(2, x)
    n = ml.ml_sub(ml.size(c, 1), 1)
    for k in ml.ml_iter(ml.ml_colon(ml.ml_add(n, 1), 3, ml.ml_neg(2))):
        bk2 = ml.ml_sub(ml.ml_add(ml.ml_get(c, k), ml.ml_times(x, bk1)), bk2)
        bk1 = ml.ml_sub(ml.ml_add(ml.ml_get(c, ml.ml_sub(k, 1)), ml.ml_times(x, bk2)), bk1)
    if ml.ml_bool(ml.mod(n, 2)):
        tmp = bk1
        bk1 = ml.ml_sub(ml.ml_add(ml.ml_get(c, 2), ml.ml_times(x, bk1)), bk2)
        bk2 = tmp
    y = ml.ml_sub(ml.ml_add(ml.ml_get(c, 1), ml.ml_times(ml.ml_mtimes(0.5, x), bk1)), bk2)
    return y

def clenshaw_vec(x: Any = _UNSET, c: Any = _UNSET) -> Any:
    y = ml.ml_empty()
    x = ml.repmat(ml.ml_get(x, ml.ML_COLON), 1, ml.size(c, 2))
    bk1 = ml.zeros(ml.size(x, 1), ml.size(c, 2))
    bk2 = bk1
    e = ml.ones(ml.size(x, 1), 1)
    x = ml.ml_mtimes(2, x)
    n = ml.ml_sub(ml.size(c, 1), 1)
    for k in ml.ml_iter(ml.ml_colon(ml.ml_add(n, 1), 3, ml.ml_neg(2))):
        bk2 = ml.ml_sub(ml.ml_add(ml.ml_mtimes(e, ml.ml_get(c, k, ml.ML_COLON)), ml.ml_times(x, bk1)), bk2)
        bk1 = ml.ml_sub(ml.ml_add(ml.ml_mtimes(e, ml.ml_get(c, ml.ml_sub(k, 1), ml.ML_COLON)), ml.ml_times(x, bk2)), bk1)
    if ml.ml_bool(ml.mod(n, 2)):
        tmp = bk1
        bk1 = ml.ml_sub(ml.ml_add(ml.ml_mtimes(e, ml.ml_get(c, 2, ml.ML_COLON)), ml.ml_times(x, bk1)), bk2)
        bk2 = tmp
    y = ml.ml_sub(ml.ml_add(ml.ml_mtimes(e, ml.ml_get(c, 1, ml.ML_COLON)), ml.ml_times(ml.ml_mtimes(0.5, x), bk1)), bk2)
    return y
