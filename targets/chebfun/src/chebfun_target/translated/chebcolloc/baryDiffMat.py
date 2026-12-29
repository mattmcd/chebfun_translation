"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebcolloc/baryDiffMat.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
baryWeights = LazySymbol('chebfun_target.translated.baryWeights', 'baryWeights')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def baryDiffMat(x: Any = _UNSET, w: Any = _UNSET, k: Any = _UNSET, t: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (x, w, k, t) if _a is not _UNSET])
    D = ml.ml_empty()
    Dw = ml.ml_empty()
    Dx = ml.ml_empty()
    N = ml.length(x)
    if ml.ml_bool(ml.ml_eq(N, 0)):
        D = ml.ml_empty()
        return D
    elif ml.ml_bool(ml.ml_eq(N, 1)):
        D = 0
        return D
    if ml.ml_bool(ml.ml_lt(_nargin, 3)):
        k = 1
    if ml.ml_bool(ml.ml_eq(k, 0)):
        D = ml.eye(N)
        return D
    if ml.ml_bool(ml.ml_lt(_nargin, 2)):
        w = baryWeights(x)
    if ml.ml_bool(ml.ml_ne(ml.length(x), ml.length(w))):
        ml.error('CHEBFUN:COLLOC:baryDiffMat:xwlengths', 'length(x) must equal length(w).')
    ii = ml.ml_transpose(ml.ml_colon(1, ml.ml_mpower(N, 2), ml.ml_add(N, 1)))
    if ml.ml_bool(ml.ml_eq(_nargin, 4)):
        t = ml.flipud(t)
        Dx = ml.ml_mtimes(2, ml.bsxfun((lambda t, tp: ml.ml_times(ml.sin(ml.ml_add(t, tp)), ml.sin(ml.ml_sub(t, tp)))), ml.ml_mrdivide(t, 2), ml.ml_mrdivide(ml.ml_transpose(t), 2)))
    else:
        Dx = ml.bsxfun(ml.ml_sub, x, ml.ml_transpose(x))
    DxRot = ml.rot90(Dx, 2)
    idxTo = ml.rot90(ml.ml_not(ml.triu(ml.ones(N))))
    Dx = ml.ml_set_cow(Dx, ml.ml_neg(ml.ml_get(DxRot, idxTo)), idxTo)
    Dx = ml.ml_set_cow(Dx, 1, ii)
    Dxi = ml.ml_rdivide(1, Dx)
    Dw = ml.bsxfun(ml.ml_rdivide, ml.ml_transpose(w), w)
    Dw = ml.ml_set_cow(Dw, 0, ii)
    D = ml.ml_times(Dw, Dxi)
    D = ml.ml_set_cow(D, 0, ii)
    D = ml.ml_set_cow(D, ml.ml_neg(ml.sum(D, 2)), ii)
    D = ml.ml_set_cow(D, ml.ml_neg(ml.ml_get(D, ml.ml_get(ii, ml.ml_colon(1, ml.floor(ml.ml_mrdivide(N, 2)))))), ml.ml_get(ii, ml.ml_colon(ml.ml_end(ii, 0, 1), ml.ml_add(ml.ml_sub(N, ml.floor(ml.ml_mrdivide(N, 2))), 1), ml.ml_neg(1))))
    if ml.ml_bool(ml.ml_eq(k, 1)):
        return D
    D = ml.ml_times(ml.ml_mtimes(2, D), ml.ml_sub(ml.repmat(ml.ml_get(D, ii), 1, N), Dxi))
    D = ml.ml_set_cow(D, 0, ii)
    D = ml.ml_set_cow(D, ml.ml_neg(ml.sum(D, 2)), ii)
    for n in ml.ml_iter(ml.ml_colon(3, k)):
        D = ml.ml_times(ml.ml_mtimes(n, Dxi), ml.ml_sub(ml.ml_times(Dw, ml.repmat(ml.ml_get(D, ii), 1, N)), D))
        D = ml.ml_set_cow(D, 0, ii)
        D = ml.ml_set_cow(D, ml.ml_neg(ml.sum(D, 2)), ii)
    return D
