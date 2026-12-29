"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/revaltrig.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def revaltrig(zz: Any = _UNSET, zj: Any = _UNSET, fj: Any = _UNSET, wj: Any = _UNSET, form: Any = _UNSET) -> Any:
    r = ml.ml_empty()
    m = ml.numel(zj)
    zv = ml.ml_get(zz, ml.ML_COLON)
    if ml.ml_bool(ml.strcmp(form, 'even')):
        cst = (lambda x: ml.cot(x))
    elif ml.ml_bool(ml.strcmp(form, 'odd')):
        cst = (lambda x: ml.csc(x))
    CC = ml.ml_get(cst, ml.ml_mrdivide(ml.bsxfun(ml.ml_sub, zv, ml.ml_transpose(zj)), 2))
    r = ml.ml_rdivide(ml.ml_mtimes(CC, ml.ml_times(wj, fj)), ml.ml_mtimes(CC, wj))
    if ml.ml_bool(ml.strcmp(form, 'odd')):
        r = ml.ml_set_cow(r, ml.ml_rdivide(ml.sum(ml.ml_times(ml.ml_times(wj, fj), ml.exp(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_neg(1j), zj), 2)))), ml.sum(ml.ml_times(wj, ml.exp(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_neg(1j), zj), 2))))), ml.ml_and(ml.isinf(ml.real(ml.ml_mrdivide(zv, 1j))), ml.ml_gt(ml.real(ml.ml_mrdivide(zv, 1j)), 0)))
        r = ml.ml_set_cow(r, ml.ml_rdivide(ml.sum(ml.ml_times(ml.ml_times(wj, fj), ml.exp(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_pos(1j), zj), 2)))), ml.sum(ml.ml_times(wj, ml.exp(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_pos(1j), zj), 2))))), ml.ml_and(ml.isinf(ml.real(ml.ml_mrdivide(zv, 1j))), ml.ml_lt(ml.real(ml.ml_mrdivide(zv, 1j)), 0)))
    elif ml.ml_bool(ml.strcmp(form, 'even')):
        r = ml.ml_set_cow(r, ml.ml_rdivide(ml.sum(ml.ml_times(wj, fj)), ml.sum(wj)), ml.isinf(ml.real(ml.ml_mrdivide(zv, 1j))))
    ii = ml.find(ml.isnan(r))
    for jj in ml.ml_iter(ml.ml_colon(1, ml.length(ii))):
        if ml.ml_bool((ml.ml_bool(ml.isnan(ml.ml_get(zv, ml.ml_get(ii, jj)))) or ml.ml_bool(ml.ml_not(ml.any(ml.ml_eq(ml.ml_get(zv, ml.ml_get(ii, jj)), zj)))))):
            pass
        else:
            r = ml.ml_set_cow(r, ml.ml_get(fj, ml.ml_eq(ml.ml_get(zv, ml.ml_get(ii, jj)), zj)), ml.ml_get(ii, jj))
    r = ml.reshape(r, ml.size(zz))
    return r
