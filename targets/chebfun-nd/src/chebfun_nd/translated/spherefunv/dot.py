"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefunv/dot.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def dot(F: Any = _UNSET, G: Any = _UNSET) -> Any:
    f = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.isempty(F)) or ml.ml_bool(ml.isempty(G)))):
        f = spherefun()
        return f
    Fc = ml.ml_getfield(F, 'components')
    Gc = ml.ml_getfield(G, 'components')
    f = ml.ml_add(ml.ml_add(ml.ml_times(ml.ml_cell_get(Fc, 1), ml.ml_cell_get(Gc, 1)), ml.ml_times(ml.ml_cell_get(Fc, 2), ml.ml_cell_get(Gc, 2))), ml.ml_times(ml.ml_cell_get(Fc, 3), ml.ml_cell_get(Gc, 3)))
    return f
