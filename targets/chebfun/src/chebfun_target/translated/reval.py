"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/reval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def reval(zz: Any = _UNSET, zj: Any = _UNSET, fj: Any = _UNSET, wj: Any = _UNSET) -> Any:
    r = ml.ml_empty()
    zv = ml.ml_get(zz, ml.ML_COLON)
    CC = ml.ml_rdivide(1, ml.bsxfun(ml.ml_sub, zv, ml.ml_transpose(zj)))
    r = ml.ml_rdivide(ml.ml_mtimes(CC, ml.ml_times(wj, fj)), ml.ml_mtimes(CC, wj))
    r = ml.ml_set_cow(r, ml.ml_rdivide(ml.sum(ml.ml_times(wj, fj)), ml.sum(wj)), ml.isinf(zv))
    ii = ml.find(ml.isnan(r))
    for jj in ml.ml_iter(ml.ml_colon(1, ml.length(ii))):
        if ml.ml_bool((ml.ml_bool(ml.isnan(ml.ml_get(zv, ml.ml_get(ii, jj)))) or ml.ml_bool(ml.ml_not(ml.any(ml.ml_eq(ml.ml_get(zv, ml.ml_get(ii, jj)), zj)))))):
            pass
        else:
            r = ml.ml_set_cow(r, ml.ml_get(fj, ml.ml_eq(ml.ml_get(zv, ml.ml_get(ii, jj)), zj)), ml.ml_get(ii, jj))
    r = ml.reshape(r, ml.size(zz))
    return r
