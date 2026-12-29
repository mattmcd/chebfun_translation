"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfunv/cross.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfunv = LazySymbol('chebfun_nd.translated.ballfunv._class', 'ballfunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def cross(F: Any = _UNSET, G: Any = _UNSET) -> Any:
    H = ml.ml_empty()
    Fc = ml.ml_getfield(F, 'comp')
    Gc = ml.ml_getfield(G, 'comp')
    if ml.ml_bool((ml.ml_bool(ml.isempty(F)) or ml.ml_bool(ml.isempty(G)))):
        H = ballfunv()
        return H
    H = ml.ml_vertcat(ml.ml_sub(ml.ml_times(ml.ml_cell_get(Fc, 2), ml.ml_cell_get(Gc, 3)), ml.ml_times(ml.ml_cell_get(Fc, 3), ml.ml_cell_get(Gc, 2))), ml.ml_sub(ml.ml_times(ml.ml_cell_get(Fc, 3), ml.ml_cell_get(Gc, 1)), ml.ml_times(ml.ml_cell_get(Fc, 1), ml.ml_cell_get(Gc, 3))), ml.ml_sub(ml.ml_times(ml.ml_cell_get(Fc, 1), ml.ml_cell_get(Gc, 2)), ml.ml_times(ml.ml_cell_get(Fc, 2), ml.ml_cell_get(Gc, 1))))
    return H
