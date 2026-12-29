"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfunv/times.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfunv = LazySymbol('chebfun_nd.translated.ballfunv._class', 'ballfunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def times(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    h = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.isempty(f)) or ml.ml_bool(ml.isempty(g)))):
        h = ballfunv()
        return h
    fIsBallfun = ml.isa(f, 'ballfun')
    gIsBallfun = ml.isa(g, 'ballfun')
    if ml.ml_bool(fIsBallfun):
        G = ml.ml_getfield(g, 'comp')
        h = ml.ml_vertcat(ml.ml_times(f, ml.ml_cell_get(G, 1)), ml.ml_times(f, ml.ml_cell_get(G, 2)), ml.ml_times(f, ml.ml_cell_get(G, 3)))
    elif ml.ml_bool(gIsBallfun):
        F = ml.ml_getfield(f, 'comp')
        h = ml.ml_vertcat(ml.ml_times(ml.ml_cell_get(F, 1), g), ml.ml_times(ml.ml_cell_get(F, 2), g), ml.ml_times(ml.ml_cell_get(F, 3), g))
    else:
        F = ml.ml_getfield(f, 'comp')
        G = ml.ml_getfield(g, 'comp')
        h = ml.ml_vertcat(ml.ml_times(ml.ml_cell_get(F, 1), ml.ml_cell_get(G, 1)), ml.ml_times(ml.ml_cell_get(F, 2), ml.ml_cell_get(G, 2)), ml.ml_times(ml.ml_cell_get(F, 3), ml.ml_cell_get(G, 3)))
    return h
