"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/barymat.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def barymat(y: Any = _UNSET, x: Any = _UNSET, w: Any = _UNSET, s: Any = _UNSET, r: Any = _UNSET, doFlip: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (y, x, w, s, r, doFlip) if _a is not _UNSET])
    if w is not _UNSET:
        w = ml.ml_copy(w)
    B = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.isempty(y)) or ml.ml_bool(ml.isempty(x)))):
        B = ml.ml_empty()
        return B
    if ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.size(x, 2), 1)) or ml.ml_bool(ml.ml_gt(ml.size(y, 2), 1)))):
        ml.error('CHEBFUN:barymat:dims', 'Inputs should be column vectors.')
    N = ml.length(x)
    M = ml.length(y)
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(M, N)) and ml.ml_bool(ml.all(ml.ml_eq(x, y))))):
        B = ml.eye(N)
        return B
    if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 3)) or ml.ml_bool(ml.isempty(w)))):
        w = ml.ones(1, N)
        w = ml.ml_set_cow(w, ml.ml_neg(1), ml.ml_colon(2, ml.ml_end(w, 0, 1), 2))
        w = ml.ml_set_cow(w, ml.ml_mtimes(0.5, ml.ml_get(w, ml.ml_horzcat(1, N))), ml.ml_horzcat(1, N))
    else:
        w = ml.reshape(w, 1, N)
    if ml.ml_bool(ml.ml_lt(_nargin, 5)):
        B = ml.bsxfun(ml.ml_sub, y, ml.ml_transpose(x))
    else:
        B = ml.ml_mtimes(2, ml.bsxfun((lambda r, s: ml.ml_times(ml.sin(ml.ml_mrdivide(ml.ml_add(s, r), 2)), ml.sin(ml.ml_mrdivide(ml.ml_sub(r, s), 2)))), ml.ml_transpose(r), s))
    if ml.ml_bool((ml.ml_bool(ml.ml_ge(M, 500)) and ml.ml_bool(ml.ml_ge(N, 1000)))):
        B = ml.bsxfun(ml.ml_rdivide, w, B)
        B = ml.bsxfun(ml.ml_rdivide, B, ml.sum(B, 2))
    else:
        for k in ml.ml_iter(ml.ml_colon(1, N)):
            B = ml.ml_set_cow(B, ml.ml_rdivide(ml.ml_get(w, k), ml.ml_get(B, ml.ML_COLON, k)), ml.ML_COLON, k)
        c = ml.ml_rdivide(1, ml.sum(B, 2))
        for j in ml.ml_iter(ml.ml_colon(1, M)):
            B = ml.ml_set_cow(B, ml.ml_mtimes(ml.ml_get(B, j, ml.ML_COLON), ml.ml_get(c, j)), j, ml.ML_COLON)
    B = ml.ml_set_cow(B, 1, ml.isnan(B))
    if ml.ml_bool((ml.ml_bool(ml.ml_gt(_nargin, 5)) and ml.ml_bool(doFlip))):
        ii = ml.logical(ml.rot90(ml.tril(ml.ones(M, N)), 2))
        ii = ml.fliplr(ii)
        rot90D = ml.rot90(B, 2)
        B = ml.ml_set_cow(B, ml.ml_get(rot90D, ii), ii)
        B = ml.ml_set_cow(B, 1, ml.isnan(B))
    return B
