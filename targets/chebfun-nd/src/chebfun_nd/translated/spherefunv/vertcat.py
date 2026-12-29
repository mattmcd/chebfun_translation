"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefunv/vertcat.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')
spherefunv = LazySymbol('chebfun_nd.translated.spherefunv._class', 'spherefunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def vertcat(F: Any = _UNSET, G: Any = _UNSET) -> Any:
    if ml.ml_bool((ml.ml_bool(ml.isempty(F)) or ml.ml_bool(ml.isempty(G)))):
        F = spherefunv()
        return F
    if ml.ml_bool(ml.isa(G, 'double')):
        Fc = ml.ml_getfield(F, 'components')
        dom = ml.ml_getfield(ml.ml_cell_get(Fc, 1), 'domain')
        G = spherefun(G, ml.ml_getfield(ml.ml_cell_get(Fc, 1), 'domain'))
    elif ml.ml_bool(ml.isa(F, 'double')):
        Gc = ml.ml_getfield(G, 'components')
        dom = ml.ml_getfield(ml.ml_cell_get(Gc, 1), 'domain')
        F = spherefun(F, ml.ml_getfield(ml.ml_cell_get(Gc, 1), 'domain'))
    elif ml.ml_bool(ml.isa(G, 'spherefun')):
        if ml.ml_bool(ml.ml_not(ml.ml_dispatch('domainCheck', ml.ml_cell_get(ml.ml_getfield(F, 'components', False), 1), G))):
            ml.error('SPHEREFUN:SPHEREFUNV:vertcat:domain', 'Inconsistent domains.')
        dom = ml.ml_getfield(G, 'domain')
    else:
        ml.error('SPHEREFUN:SPHEREFUNV:vertcat:notSupported', 'Vertical concatenation of these objects is not supported.')
    if ml.ml_bool(ml.isa(F, 'spherefunv')):
        op = ml.ml_horzcat(ml.ml_getfield(F, 'components'), ml.ml_cell((G,)))
    else:
        op = ml.ml_horzcat(ml.ml_cell((F,)), ml.ml_getfield(G, 'components'))
    F = spherefunv(op, dom)
    return F
