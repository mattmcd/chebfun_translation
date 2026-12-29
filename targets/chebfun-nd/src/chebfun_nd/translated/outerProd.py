"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/outerProd.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def outerProd(f: Any = _UNSET, g: Any = _UNSET, h: Any = _UNSET) -> Any:
    k = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isempty(f)) or ml.ml_bool(ml.isempty(g)))) or ml.ml_bool(ml.isempty(h)))):
        k = chebfun3()
        return k
    if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isa(f, 'chebfun'))) or ml.ml_bool(ml.ml_not(ml.isa(g, 'chebfun'))))) or ml.ml_bool(ml.ml_not(ml.isa(h, 'chebfun'))))):
        ml.error('CHEBFUN:CHEBFUN3:outerProd:badInputs', 'Outer product must involve three chebfun objects.')
    fdom = domain(f)
    gdom = domain(g)
    hdom = domain(h)
    dom = ml.ml_horzcat(fdom, gdom, hdom)
    k = chebfun3()
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.size(f, 2), ml.size(g, 2))) and ml.ml_bool(ml.ml_eq(ml.size(f, 2), ml.size(h, 2))))):
        k = ml.ml_setfield(k, 'cols', f)
        k = ml.ml_setfield(k, 'rows', g)
        k = ml.ml_setfield(k, 'tubes', h)
        k = ml.ml_setfield(k, 'core', ml.zeros(ml.size(f, 2), ml.size(g, 2), ml.size(h, 2)))
        for i in ml.ml_iter(ml.ml_colon(1, ml.size(f, 2))):
            _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(k, 'core'), 1, i, i, i)
            k = ml.ml_setfield(k, 'core', _nested_tmp)
        k = ml.ml_setfield(k, 'domain', dom)
    else:
        ml.error('CHEBFUN:CHEBFUN3:outerProd:sizes', 'Sizes not consistent for outer product.')
    return k
