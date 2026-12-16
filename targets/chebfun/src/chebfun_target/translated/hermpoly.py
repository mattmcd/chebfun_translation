"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/hermpoly.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def hermpoly(n: Any = _UNSET, type: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (n, type) if _a is not _UNSET])
    H = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        type = 'phys'
    if ml.ml_bool(ml.strcmpi(type, 'prob')):
        normtype = 1
    else:
        normtype = 2
    x = chebfun((lambda x: x), ml.ml_horzcat(ml.ml_neg(ml.inf), ml.inf))
    H = chebfun((lambda x: ml.ml_add(1, ml.ml_mtimes(0, x))), ml.ml_horzcat(ml.ml_neg(ml.inf), ml.inf))
    if ml.ml_bool(ml.ml_eq(normtype, 1)):
        H = ml.ml_horzcat(H, x)
        for k in ml.ml_iter(ml.ml_colon(2, ml.max(n))):
            Hk = ml.ml_sub(ml.ml_times(x, ml.ml_get(H, ml.ML_COLON, k)), ml.ml_mtimes(ml.ml_sub(k, 1), ml.ml_get(H, ml.ML_COLON, ml.ml_sub(k, 1))))
            H = ml.ml_horzcat(H, Hk)
    else:
        H = ml.ml_horzcat(H, ml.ml_mtimes(2, x))
        for k in ml.ml_iter(ml.ml_colon(2, ml.max(n))):
            Hk = ml.ml_sub(ml.ml_times(ml.ml_times(2, x), ml.ml_get(H, ml.ML_COLON, k)), ml.ml_mtimes(ml.ml_mtimes(2, ml.ml_sub(k, 1)), ml.ml_get(H, ml.ML_COLON, ml.ml_sub(k, 1))))
            H = ml.ml_horzcat(H, Hk)
    H = ml.ml_get(H, ml.ML_COLON, ml.ml_add(n, 1))
    return H
