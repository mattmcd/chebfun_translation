"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/max2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def max2(f: Any = _UNSET, g: Any = _UNSET, dims: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, g, dims) if _a is not _UNSET])
    h = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        ml.error('CHEBFUN:CHEBFUN3:max2:input', 'CHEBFUN3 is empty')
    if ml.ml_bool(ml.ml_lt(_nargin, 2)):
        g = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 3)):
        dims = ml.ml_horzcat(1, 2)
    if ml.ml_bool((ml.ml_bool(ml.ml_gt(_nargin, 1)) and ml.ml_bool(ml.ml_not(ml.isempty(g))))):
        ml.error('CHEBFUN:CHEBFUN3:max2:twoCHEBFUN3Inputs', 'Unable to maximize two CHEBFUN3 objects.')
    dom = ml.ml_getfield(f, 'domain')
    n = 129
    if ml.ml_bool((ml.ml_bool(ml.all(ml.ml_eq(dims, ml.ml_horzcat(1, 2)))) or ml.ml_bool(ml.all(ml.ml_eq(dims, ml.ml_horzcat(2, 1)))))):
        vals = ml.ml_dispatch('sample', f, n, n, n)
        temp = chebfun3.unfold(vals, ml.ml_array(3))
        h = chebfun(ml.max(temp, ml.ml_empty(), 2), ml.ml_get(dom, ml.ml_colon(5, 6)), 'splitting', 'on')
        h = ml.ml_dispatch('simplify', h)
    elif ml.ml_bool((ml.ml_bool(ml.all(ml.ml_eq(dims, ml.ml_horzcat(1, 3)))) or ml.ml_bool(ml.all(ml.ml_eq(dims, ml.ml_horzcat(3, 1)))))):
        vals = ml.ml_dispatch('sample', f, n, n, n)
        temp = chebfun3.unfold(vals, ml.ml_array(2))
        h = chebfun(ml.max(temp, ml.ml_empty(), 2), ml.ml_get(dom, ml.ml_colon(3, 4)), 'splitting', 'on')
        h = ml.ml_dispatch('simplify', h)
    elif ml.ml_bool((ml.ml_bool(ml.all(ml.ml_eq(dims, ml.ml_horzcat(2, 3)))) or ml.ml_bool(ml.all(ml.ml_eq(dims, ml.ml_horzcat(3, 2)))))):
        vals = ml.ml_dispatch('sample', f, n, n, n)
        temp = chebfun3.unfold(vals, ml.ml_array(1))
        h = chebfun(ml.max(temp, ml.ml_empty(), 2), ml.ml_get(dom, ml.ml_colon(1, 2)), 'splitting', 'on')
        h = ml.ml_dispatch('simplify', h)
    elif ml.ml_bool(ml.ml_eq(dims, 0)):
        ml.error('CHEBFUN:CHEBFUN3:max2:dims', 'Dimension arguments must be two positive integer scalars within indexing range.')
    else:
        h = f
    return h
