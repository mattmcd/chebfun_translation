"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/trigBary.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
trigBaryWeights = LazySymbol('chebfun_target.translated.trigBaryWeights', 'trigBaryWeights')
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def trigBary(x: Any = _UNSET, fvals: Any = _UNSET, xk: Any = _UNSET, dom: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (x, fvals, xk, dom) if _a is not _UNSET])
    if fvals is not _UNSET:
        fvals = ml.ml_copy(fvals)
    if xk is not _UNSET:
        xk = ml.ml_copy(xk)
    fx = ml.ml_empty()
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, fvals)
    n = _out_0
    m = _out_1
    sizex = ml.size(x)
    ndimsx = ml.ndims(x)
    if ml.ml_bool((ml.ml_bool(ml.ml_gt(m, 1)) and ml.ml_bool(ml.ml_gt(ndimsx, 2)))):
        ml.error('CHEBFUN:trigBary:evalArrayAtNDArray', ml.ml_horzcat('TRIGBARY does not support evaluation of vectors of polynomials at ', 'inputs with more than two dimensions.'))
    if ml.ml_bool(ml.ml_gt(ml.min(ml.size(xk)), 1)):
        ml.error('CHEBFUN:trigBary:xVector', 'xk must be a vector.')
    if ml.ml_bool(ml.ml_lt(_nargin, 4)):
        dom = ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi)
    if ml.ml_bool(ml.ml_lt(_nargin, 3)):
        xk = trigtech.trigpts(n, ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi))
    a = ml.ml_get(dom, 1)
    b = ml.ml_get(dom, 2)
    xk = ml.ml_mtimes(ml.ml_mrdivide(ml.pi, ml.ml_sub(b, a)), ml.ml_sub(ml.ml_sub(ml.ml_mtimes(2, xk), a), b))
    x = ml.ml_mtimes(ml.ml_mrdivide(ml.pi, ml.ml_sub(b, a)), ml.ml_sub(ml.ml_sub(ml.ml_mtimes(2, x), a), b))
    xkMax = ml.max(xk)
    xkMin = ml.min(xk)
    if ml.ml_bool((ml.ml_bool(ml.ml_gt(xkMax, ml.ml_add(ml.pi, ml.ml_mtimes(10, ml.eps)))) or ml.ml_bool(ml.ml_lt(xkMin, ml.ml_sub(ml.ml_neg(ml.pi), ml.ml_mtimes(10, ml.eps)))))):
        ml.error('CHEBFUN:trigbary:invalidNodes', 'nodes XK must lie within the domain')
    if ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_horzcat(ml.ml_get(xk, 1), ml.ml_get(xk, ml.ml_end(xk, 0, 1))), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi))), ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), ml.eps))):
        xk = ml.ml_set_cow(xk, ml.ml_empty(), ml.ml_end(xk, 0, 1))
        fvals = ml.ml_set_cow(fvals, ml.ml_mrdivide(ml.ml_add(ml.ml_get(fvals, 1, ml.ML_COLON), ml.ml_get(fvals, ml.ml_end(fvals, 0, 2), ml.ML_COLON)), 2), 1, ml.ML_COLON)
        fvals = ml.ml_set_cow(fvals, ml.ml_empty(), ml.ml_end(fvals, 0, 2), ml.ML_COLON)
    vk = trigBaryWeights(xk)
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
    if ml.ml_bool(ml.ml_eq(ml.rem(n, 2), 0)):
        s = ml.sum(xk)
        if ml.ml_bool(ml.ml_lt(ml.abs(ml.rem(s, ml.pi)), ml.ml_mtimes(ml.ml_mtimes(4, ml.pi), ml.eps))):
            c = 0
        else:
            c = ml.cot(ml.ml_mrdivide(s, 2))
        ctsc = (lambda c=c: (lambda x: ml.ml_add(ml.cot(x), c)))()
    else:
        ctsc = (lambda x: ml.csc(x))
    num = ml.zeros(ml.size(x, 1), m)
    denom = num
    for j in ml.ml_iter(ml.ml_colon(1, ml.length(xk))):
        tmp = ml.ml_mtimes(ml.ml_get(vk, j), ml.ml_get(ctsc, ml.ml_mrdivide(ml.ml_sub(x, ml.ml_get(xk, j)), 2)))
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
