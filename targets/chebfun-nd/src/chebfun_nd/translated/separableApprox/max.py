"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/max.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def max(f: Any = _UNSET, g: Any = _UNSET, dim: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, g, dim) if _a is not _UNSET])
    h = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        ml.error('CHEBFUN:SEPARABLEAPPROX:max:input', 'SEPARABLEAPPROX is empty')
    if ml.ml_bool(ml.ml_lt(_nargin, 2)):
        g = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 3)):
        dim = 1
    if ml.ml_bool((ml.ml_bool(ml.ml_gt(_nargin, 1)) and ml.ml_bool(ml.ml_not(ml.isempty(g))))):
        ml.error('CHEBFUN:SEPARABLEAPPROX:max:twoSeparableApproxInputs', 'Unable to maximize two SEPARABLEAPPROX objects.')
    dom = ml.ml_getfield(f, 'domain')
    n = 2049
    if ml.ml_bool(ml.ml_eq(dim, 1)):
        vals = ml.ml_dispatch('sample', f, n, n)
        h = chebfun(ml.ml_transpose(ml.max(vals)), ml.ml_get(dom, ml.ml_colon(1, 2)), 'splitting', 'on')
        h = ml.ml_dispatch('simplify', ml.ml_transpose(h), ml.ml_empty(), 'globaltol')
    elif ml.ml_bool(ml.ml_eq(dim, 2)):
        vals = ml.ml_dispatch('sample', f, n, n)
        h = chebfun(ml.max(vals, ml.ml_empty(), 2), ml.ml_get(dom, ml.ml_colon(3, 4)), 'splitting', 'on')
        h = ml.ml_dispatch('simplify', h, ml.ml_empty(), 'globaltol')
    elif ml.ml_bool(ml.ml_eq(dim, 0)):
        ml.error('CHEBFUN:SEPARABLEAPPROX:max:dim', 'Dimension argument must be a positive integer scalar within indexing range.')
    else:
        h = f
    return h
