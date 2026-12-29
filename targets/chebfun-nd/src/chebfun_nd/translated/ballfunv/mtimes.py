"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfunv/mtimes.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfunv = LazySymbol('chebfun_nd.translated.ballfunv._class', 'ballfunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mtimes(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    h = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.isempty(f)) or ml.ml_bool(ml.isempty(g)))):
        h = ballfunv()
        return h
    fIsBallfunv = ml.isa(f, 'ballfunv')
    gIsBallfunv = ml.isa(g, 'ballfunv')
    fIsBallfun = ml.isa(f, 'ballfun')
    gIsBallfun = ml.isa(g, 'ballfun')
    if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isnumeric(g)) or ml.ml_bool(gIsBallfun))) and ml.ml_bool(fIsBallfunv))):
        F = ml.ml_getfield(f, 'comp')
        h = ballfunv(ml.ml_mtimes(g, ml.ml_cell_get(F, 1)), ml.ml_mtimes(g, ml.ml_cell_get(F, 2)), ml.ml_mtimes(g, ml.ml_cell_get(F, 3)))
    elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isnumeric(f)) or ml.ml_bool(fIsBallfun))) and ml.ml_bool(gIsBallfunv))):
        G = ml.ml_getfield(g, 'comp')
        h = ballfunv(ml.ml_mtimes(f, ml.ml_cell_get(G, 1)), ml.ml_mtimes(f, ml.ml_cell_get(G, 2)), ml.ml_mtimes(f, ml.ml_cell_get(G, 3)))
    elif ml.ml_bool((ml.ml_bool(fIsBallfunv) and ml.ml_bool(gIsBallfunv))):
        h = ml.ml_times(f, g)
    else:
        ml.error('BALLFUNV:mtimes:unknown', ml.ml_horzcat("Undefined function 'mtimes' for input arguments of type ", '%s and %s.'), ml.class_(f), ml.class_(g))
    return h
