"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/polyfit.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')
leg2cheb = LazySymbol('chebfun_target.translated.leg2cheb', 'leg2cheb')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def polyfit(y: Any = _UNSET, n: Any = _UNSET) -> Any:
    f = ml.ml_empty()
    c = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isscalar(n))) or ml.ml_bool(ml.ml_ne(ml.round(n), n)))):
        ml.error('CHEBFUN:CHEBFUN:polyfit:input2', 'N must be scalar integer.')
    if ml.ml_bool(ml.any(ml.isinf(ml.ml_getfield(y, 'domain')))):
        ml.error('CHEBFUN:CHEBFUN:polyfit:unbounded', 'Unbounded domains are not supported.')
    if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_gt(n, ml.length(y))) and ml.ml_bool(ml.ml_eq(ml.numel(ml.ml_getfield(y, 'funs')), 1)))) and ml.ml_bool(ml.isa(ml.ml_getfield(ml.ml_cell_get(ml.ml_getfield(y, 'funs', False), 1), 'onefun'), 'chebtech')))):
        f = y
        return f
    if ml.ml_bool(ml.ml_dispatch('isPeriodicTech', y)):
        c = ml.ml_dispatch('truncCoeffs', ml.ml_cell_get(ml.ml_getfield(y, 'funs', False), 1), n)
        f = chebfun(c, ml.ml_getfield(y, 'domain'), 'coeffs', 'periodic')
        return f
    cleg = ml.ml_dispatch('legcoeffs', y, ml.ml_add(n, 1))
    c = ml.zeros(ml.size(cleg))
    for k in ml.ml_iter(ml.ml_colon(1, ml.size(c, 2))):
        c = ml.ml_set_cow(c, leg2cheb(ml.ml_get(cleg, ml.ML_COLON, k)), ml.ML_COLON, k)
    f = chebfun(c, domain(y, 'ends'), 'coeffs')
    if ml.ml_bool(ml.ml_getfield(y, 'isTransposed')):
        f = ml.ml_transpose(f)
    return f
