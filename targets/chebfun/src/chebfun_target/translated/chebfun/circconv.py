"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/circconv.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def circconv(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    h = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.isempty(f)) or ml.ml_bool(ml.isempty(g)))):
        h = chebfun()
        return h
    if ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.ml_dispatch('numColumns', f), 1)) or ml.ml_bool(ml.ml_gt(ml.ml_dispatch('numColumns', g), 1)))):
        ml.error('CHEBFUN:circconv:quasi', 'No support for array-valued CHEBFUN objects.')
    if ml.ml_bool(ml.xor(ml.ml_getfield(ml.ml_get(f, 1), 'isTransposed'), ml.ml_getfield(ml.ml_get(g, 1), 'isTransposed'))):
        ml.error('CHEBFUN:circconv:transposed', 'CHEBFUN dimensions do not agree.')
    if ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.numel(ml.ml_getfield(f, 'funs')), 1)) or ml.ml_bool(ml.ml_gt(ml.numel(ml.ml_getfield(g, 'funs')), 1)))):
        ml.error('CHEBFUN:circconv:pwsmooth', 'No support for piecewise-smooth CHEBFUN objects.')
    if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isa(ml.ml_getfield(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), 1), 'onefun'), 'trigtech'))) or ml.ml_bool(ml.ml_not(ml.isa(ml.ml_getfield(ml.ml_cell_get(ml.ml_getfield(g, 'funs', False), 1), 'onefun'), 'trigtech'))))):
        ml.error('CHEBFUN:circconv:chebyshev', 'No support for Chebyshev-based CHEBFUN objects.')
    _out_0, _out_1 = ml.ml_call_nargout(2, domain, f)
    a = _out_0
    b = _out_1
    _out_0, _out_1 = ml.ml_call_nargout(2, domain, g)
    c = _out_0
    d = _out_1
    if ml.ml_bool((ml.ml_bool(ml.ml_ne(a, c)) or ml.ml_bool(ml.ml_ne(b, d)))):
        ml.error('CHEBFUN:circconv:domain', 'Domains of f and g must match.')
    if ml.ml_bool(ml.any(ml.ml_not(ml.isfinite(ml.ml_horzcat(a, b, c, d))))):
        ml.error('CHEBFUN:circconv:unbnddomain', 'Domains of f and g must be finite.')
    h = chebfun(ml.ml_dispatch('circconv', ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), 1), ml.ml_cell_get(ml.ml_getfield(g, 'funs', False), 1)), domain(f))
    return h
