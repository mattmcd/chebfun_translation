"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/bary.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def bary(x: Any = _UNSET, fvals: Any = _UNSET, xk: Any = _UNSET, vk: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (x, fvals, xk, vk) if _a is not _UNSET])
    fx = ml.ml_empty()
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, fvals)
    n = _out_0
    m = _out_1
    sizex = ml.size(x)
    ndimsx = ml.ndims(x)
    if ml.ml_bool((ml.ml_bool(ml.ml_gt(m, 1)) and ml.ml_bool(ml.ml_gt(ndimsx, 2)))):
        ml.error('CHEBFUN:bary:evalArrayAtNDArray', ml.ml_horzcat('BARY does not support evaluation of vectors of polynomials at ', 'inputs with more than two dimensions.'))
    if ml.ml_bool(ml.ml_lt(_nargin, 3)):
        xk = chebtech2.chebpts(n)
    if ml.ml_bool(ml.ml_lt(_nargin, 4)):
        vk = chebtech2.barywts(n)
    if ml.ml_bool(ml.ml_not(ml.all(sizex))):
        fx = x
        return fx
    if ml.ml_bool((ml.ml_bool(ml.ml_gt(ndimsx, 2)) or ml.ml_bool(ml.ml_gt(ml.ml_get(sizex, 2), 1)))):
        x = ml.ml_get(x, ml.ML_COLON)
    if ml.ml_bool(ml.ml_eq(n, 1)):
        fx = ml.repmat(fvals, ml.length(x), 1)
        return fx
    if ml.ml_bool(ml.any(ml.isnan(fvals))):
        fx = ml.ml_nan(ml.length(x), m)
        return fx
    if ml.ml_bool(ml.ml_lt(ml.numel(x), ml.ml_mtimes(4, ml.length(xk)))):
        fx = ml.zeros(ml.size(x, 1), m)
        for j in ml.ml_iter(ml.ml_colon(1, ml.numel(x))):
            xx = ml.ml_rdivide(vk, ml.ml_sub(ml.ml_get(x, j), xk))
            fx = ml.ml_set_cow(fx, ml.ml_mrdivide(ml.ml_mtimes(ml.ml_transpose(xx), fvals), ml.sum(xx)), j, ml.ML_COLON)
    else:
        num = ml.zeros(ml.size(x, 1), m)
        denom = num
        for j in ml.ml_iter(ml.ml_colon(1, ml.length(xk))):
            tmp = ml.ml_rdivide(ml.ml_get(vk, j), ml.ml_sub(x, ml.ml_get(xk, j)))
            num = ml.ml_add(num, ml.bsxfun(ml.ml_times, tmp, ml.ml_get(fvals, j, ml.ML_COLON)))
            denom = ml.bsxfun(ml.ml_add, denom, tmp)
        fx = ml.ml_rdivide(num, denom)
    for k in ml.ml_iter(ml.ml_ctranspose(ml.find(ml.isnan(ml.ml_get(fx, ml.ML_COLON, 1))))):
        index = ml.find(ml.ml_eq(ml.ml_get(x, k), xk), 1)
        if ml.ml_bool(ml.ml_not(ml.isempty(index))):
            fx = ml.ml_set_cow(fx, ml.ml_get(fvals, index, ml.ML_COLON), k, ml.ML_COLON)
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(m, 1)) and ml.ml_bool((ml.ml_bool(ml.ml_gt(ndimsx, 2)) or ml.ml_bool(ml.ml_gt(ml.ml_get(sizex, 2), 1)))))):
        fx = ml.reshape(fx, sizex)
    elif ml.ml_bool((ml.ml_bool(ml.ml_gt(m, 1)) and ml.ml_bool((ml.ml_bool(ml.ml_eq(ndimsx, 2)) or ml.ml_bool(ml.ml_gt(ml.ml_get(sizex, 2), 1)))))):
        fx = ml.reshape(fx, ml.ml_get(sizex, 1), ml.ml_mrdivide(ml.ml_mtimes(m, ml.numel(x)), ml.ml_get(sizex, 1)))
    return fx
