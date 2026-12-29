"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfunv/dot.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def dot(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    h = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.isempty(f)) or ml.ml_bool(ml.isempty(g)))):
        h = ballfun()
        return h
    F = ml.ml_getfield(f, 'comp')
    G = ml.ml_getfield(g, 'comp')
    h = ml.ml_add(ml.ml_add(ml.ml_times(ml.ml_cell_get(F, 1), ml.ml_cell_get(G, 1)), ml.ml_times(ml.ml_cell_get(F, 2), ml.ml_cell_get(G, 2))), ml.ml_times(ml.ml_cell_get(F, 3), ml.ml_cell_get(G, 3)))
    return h
