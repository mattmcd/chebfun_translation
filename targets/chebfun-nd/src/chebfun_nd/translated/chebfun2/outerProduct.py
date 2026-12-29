"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2/outerProduct.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def outerProduct(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    h = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        h = chebfun2()
        return h
    if ml.ml_bool(ml.isempty(g)):
        h = chebfun2()
        return h
    if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isa(f, 'chebfun'))) or ml.ml_bool(ml.ml_not(ml.isa(g, 'chebfun'))))):
        ml.error('CHEBFUN:CHEBFUN2:outerProduct:badInputs', 'Outer product must involve two chebfun objects.')
    fdom = domain(f)
    gdom = domain(g)
    dom = ml.ml_horzcat(gdom, fdom)
    h = chebfun2()
    if ml.ml_bool(ml.ml_eq(ml.size(f, 2), ml.size(g, 1))):
        h = ml.ml_setfield(h, 'cols', f)
        h = ml.ml_setfield(h, 'rows', ml.ml_transpose(g))
        h = ml.ml_setfield(h, 'pivotValues', ml.ones(ml.size(f, 2), 1))
        h = ml.ml_setfield(h, 'domain', dom)
    else:
        ml.error('CHEBFUN:CHEBFUN2:outerProduct:sizes', 'Sizes not consistent for outer product.')
    return h
