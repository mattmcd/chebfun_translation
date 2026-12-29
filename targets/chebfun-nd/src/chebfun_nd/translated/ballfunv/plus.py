"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfunv/plus.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfunv = LazySymbol('chebfun_nd.translated.ballfunv._class', 'ballfunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def plus(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    h = ml.ml_empty()
    fIsBallfunv = ml.isa(f, 'ballfunv')
    gIsBallfunv = ml.isa(g, 'ballfunv')
    if ml.ml_bool(ml.isempty(f)):
        h = g
        if ml.ml_bool(ml.ml_not(gIsBallfunv)):
            h = ballfunv(h)
        return h
    if ml.ml_bool(ml.isempty(g)):
        h = f
        if ml.ml_bool(ml.ml_not(fIsBallfunv)):
            h = ballfunv(h)
        return h
    if ml.ml_bool((ml.ml_bool(fIsBallfunv) and ml.ml_bool(gIsBallfunv))):
        F = ml.ml_getfield(f, 'comp')
        G = ml.ml_getfield(g, 'comp')
        h = ballfunv(ml.ml_add(ml.ml_cell_get(F, 1), ml.ml_cell_get(G, 1)), ml.ml_add(ml.ml_cell_get(F, 2), ml.ml_cell_get(G, 2)), ml.ml_add(ml.ml_cell_get(F, 3), ml.ml_cell_get(G, 3)))
    elif ml.ml_bool((ml.ml_bool(fIsBallfunv) and ml.ml_bool(ml.isnumeric(g)))):
        F = ml.ml_getfield(f, 'comp')
        h = ballfunv(ml.ml_add(ml.ml_cell_get(F, 1), g), ml.ml_add(ml.ml_cell_get(F, 2), g), ml.ml_add(ml.ml_cell_get(F, 3), g))
    elif ml.ml_bool((ml.ml_bool(ml.isnumeric(f)) and ml.ml_bool(gIsBallfunv))):
        G = ml.ml_getfield(g, 'comp')
        h = ballfunv(ml.ml_add(ml.ml_cell_get(G, 1), f), ml.ml_add(ml.ml_cell_get(G, 2), f), ml.ml_add(ml.ml_cell_get(G, 3), f))
    else:
        ml.error('BALLFUNV:plus:unknown', ml.ml_horzcat("Undefined function 'plus' for input arguments of type ", '%s and %s.'), ml.class_(f), ml.class_(g))
    return h
