"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfun/mtimes.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mtimes(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    h = ml.ml_empty()
    fIsBallfun = ml.isa(f, 'ballfun')
    gIsBallfun = ml.isa(g, 'ballfun')
    fIsBallfunv = ml.isa(g, 'ballfunv')
    if ml.ml_bool((ml.ml_bool(fIsBallfun) and ml.ml_bool(ml.isnumeric(g)))):
        h = ballfun(ml.ml_mtimes(g, ml.ml_getfield(f, 'coeffs')), 'coeffs')
    elif ml.ml_bool((ml.ml_bool(ml.isnumeric(f)) and ml.ml_bool(gIsBallfun))):
        h = ballfun(ml.ml_mtimes(f, ml.ml_getfield(g, 'coeffs')), 'coeffs')
    elif ml.ml_bool((ml.ml_bool(fIsBallfun) and ml.ml_bool(gIsBallfun))):
        h = ml.ml_times(f, g)
    elif ml.ml_bool(fIsBallfunv):
        h = ml.ml_mtimes(g, f)
    else:
        ml.error('BALLFUN:mtimes:unknown', ml.ml_horzcat("Undefined function 'mtimes' for input arguments of type ", '%s and %s.'), ml.class_(f), ml.class_(g))
    return h
