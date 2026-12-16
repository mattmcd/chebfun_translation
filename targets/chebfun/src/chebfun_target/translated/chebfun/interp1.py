"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/interp1.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
bary = LazySymbol('chebfun_target.translated.bary', 'bary')
baryWeights = LazySymbol('chebfun_target.translated.baryWeights', 'baryWeights')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')
trigBary = LazySymbol('chebfun_target.translated.trigBary', 'trigBary')
trigpts = LazySymbol('chebfun_target.translated.trigpts', 'trigpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def interp1(x: Any = _UNSET, y: Any = _UNSET, method: Any = _UNSET, dom: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (x, y, method, dom) if _a is not _UNSET])
    p = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 2)):
        method = ml.ml_empty()
        dom = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 3)):
        if ml.ml_bool(ml.ischar(method)):
            dom = ml.ml_empty()
        else:
            dom = method
            method = ml.ml_empty()
    dom = ml.double(dom)
    if ml.ml_bool(ml.isempty(method)):
        method = 'poly'
    if ml.ml_bool(ml.ml_eq(ml.size(x, 1), 1)):
        x = ml.ml_transpose(x)
    if ml.ml_bool(ml.ml_eq(ml.size(y, 1), 1)):
        y = ml.ml_transpose(y)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.sort, x)
    x = _out_0
    idx = _out_1
    if ml.ml_bool(ml.isa(y, 'chebfun')):
        y = ml.feval(y, x)
    else:
        y = ml.ml_get(y, idx, ml.ML_COLON)
    if ml.ml_bool(ml.isempty(dom)):
        dom = ml.ml_horzcat(ml.ml_get(x, 1), ml.ml_get(x, ml.ml_end(x, 0, 1)))
    _switch_val = method
    if ml.ml_switch_match(_switch_val, 'poly'):
        p = interp1Poly(x, y, dom)
    elif ml.ml_bool(ml.ml_eq(_switch_val, 'trig')) or ml.ml_bool(ml.ml_eq(_switch_val, 'periodic')):
        p = interp1Trig(x, y, dom)
    elif ml.ml_switch_match(_switch_val, 'spline'):
        p = chebfun.spline(x, y, dom)
    elif ml.ml_bool(ml.ml_eq(_switch_val, 'pchip')) or ml.ml_bool(ml.ml_eq(_switch_val, 'cubic')):
        p = chebfun.pchip(x, y, dom)
    elif ml.ml_switch_match(_switch_val, 'linear'):
        p = interp1Linear(x, y, dom)
    else:
        ml.error('CHEBFUN:CHEBFUN:interp1:method', "Unknown method '%s'", method)
    return p

def interp1Poly(x: Any = _UNSET, y: Any = _UNSET, dom: Any = _UNSET) -> Any:
    p = ml.ml_empty()
    w = baryWeights(x)
    f = (lambda w=w, x=x, y=y: (lambda z: bary(z, y, x, w)))()
    p = chebfun(f, dom, ml.length(x))
    return p

def interp1Trig(x: Any = _UNSET, y: Any = _UNSET, dom: Any = _UNSET) -> Any:
    if x is not _UNSET:
        x = ml.ml_copy(x)
    if y is not _UNSET:
        y = ml.ml_copy(y)
    p = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(ml.ml_mrdivide(ml.norm(ml.ml_sub(ml.ml_horzcat(ml.ml_get(x, 1), ml.ml_get(x, ml.ml_end(x, 0, 1))), dom)), ml.diff(dom)), ml.ml_mtimes(100, ml.eps))):
        x = ml.ml_set(x, ml.ml_empty(), ml.ml_end(x, 0, 1))
        y = ml.ml_set(y, ml.ml_mrdivide(ml.ml_add(ml.ml_get(y, 1, ml.ML_COLON), ml.ml_get(y, ml.ml_end(y, 0, 2), ml.ML_COLON)), 2), 1, ml.ML_COLON)
        y = ml.ml_set(y, ml.ml_empty(), ml.ml_end(y, 0, 2), ml.ML_COLON)
    n = ml.length(x)
    xx = trigpts(n, dom)
    fx = trigBary(xx, y, x, dom)
    p = chebfun(fx, dom, 'trig')
    return p

def interp1Linear(x: Any = _UNSET, y: Any = _UNSET, dom: Any = _UNSET) -> Any:
    p = ml.ml_empty()
    breaks = ml.unique(ml.ml_transpose(ml.ml_vertcat(ml.ml_get(dom, ml.ML_COLON), ml.ml_get(x, ml.ML_COLON))))
    numInts = ml.ml_sub(ml.numel(breaks), 1)
    xx = ml.ml_transpose(chebpts(ml.repmat(2, numInts, 1), breaks, 2))
    yy = ml.ml_dispatch('interp1', x, y, ml.ml_transpose(xx), 'linear')
    data = ml.mat2cell(yy, ml.repmat(2, numInts, 1), ml.size(yy, 2))
    p = chebfun(data, breaks, 'chebkind', 2)
    if ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.ml_get(dom, 1), ml.ml_get(x, 1))) or ml.ml_bool(ml.ml_lt(ml.ml_get(dom, ml.ml_end(dom, 0, 1)), ml.ml_get(x, ml.ml_end(x, 0, 1)))))):
        p = ml.ml_dispatch('restrict', p, dom)
    return p
