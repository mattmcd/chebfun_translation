"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/max.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def max(f: Any = _UNSET, g: Any = _UNSET, dim: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, g, dim) if _a is not _UNSET])
    h = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        ml.error('CHEBFUN:CHEBFUN3:max:input', 'CHEBFUN3 is empty')
    if ml.ml_bool(ml.ml_lt(_nargin, 2)):
        g = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 3)):
        dim = 1
    if ml.ml_bool((ml.ml_bool(ml.ml_gt(_nargin, 1)) and ml.ml_bool(ml.ml_not(ml.isempty(g))))):
        ml.error('CHEBFUN:CHEBFUN3:max:twoCHEBFUN3Inputs', 'Unable to maximize two CHEBFUN3 objects.')
    dom = ml.ml_getfield(f, 'domain')
    n = 129
    if ml.ml_bool(ml.ml_eq(dim, 1)):
        vals = ml.ml_dispatch('sample', f, n, n, n)
        h = chebfun2(ml.squeeze(ml.max(vals, ml.ml_empty(), 1)), ml.ml_get(dom, ml.ml_colon(3, 6)))
        h = ml.ml_dispatch('simplify', h)
    elif ml.ml_bool(ml.ml_eq(dim, 2)):
        vals = ml.ml_dispatch('sample', f, n, n, n)
        h = chebfun2(ml.squeeze(ml.max(vals, ml.ml_empty(), 2)), ml.ml_horzcat(ml.ml_get(dom, ml.ml_colon(1, 2)), ml.ml_get(dom, ml.ml_colon(5, 6))))
        h = ml.ml_dispatch('simplify', h)
    elif ml.ml_bool(ml.ml_eq(dim, 3)):
        vals = ml.ml_dispatch('sample', f, n, n, n)
        h = chebfun2(ml.max(vals, ml.ml_empty(), 3), ml.ml_get(dom, ml.ml_colon(1, 4)))
        h = ml.ml_dispatch('simplify', h)
    elif ml.ml_bool(ml.ml_eq(dim, 0)):
        ml.error('CHEBFUN:CHEBFUN3:max:dim', 'Dimension argument must be a positive integer scalar within indexing range.')
    else:
        h = f
    return h
