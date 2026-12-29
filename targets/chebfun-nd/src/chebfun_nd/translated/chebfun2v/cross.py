"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2v/cross.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2v = LazySymbol('chebfun_nd.translated.chebfun2v._class', 'chebfun2v')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def cross(F: Any = _UNSET, G: Any = _UNSET) -> Any:
    H = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.isempty(F)) or ml.ml_bool(ml.isempty(G)))):
        H = chebfun2v()
        return H
    Fc = ml.ml_getfield(F, 'components')
    Gc = ml.ml_getfield(G, 'components')
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.ml_getfield(F, 'nComponents'), 2)) and ml.ml_bool(ml.ml_eq(ml.ml_getfield(G, 'nComponents'), 2)))):
        H = ml.ml_sub(ml.ml_times(ml.ml_cell_get(Fc, 1), ml.ml_cell_get(Gc, 2)), ml.ml_times(ml.ml_cell_get(Fc, 2), ml.ml_cell_get(Gc, 1)))
    elif ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.ml_getfield(F, 'nComponents'), 3)) and ml.ml_bool(ml.ml_eq(ml.ml_getfield(G, 'nComponents'), 3)))):
        H = ml.ml_vertcat(ml.ml_sub(ml.ml_times(ml.ml_cell_get(Fc, 2), ml.ml_cell_get(Gc, 3)), ml.ml_times(ml.ml_cell_get(Fc, 3), ml.ml_cell_get(Gc, 2))), ml.ml_sub(ml.ml_times(ml.ml_cell_get(Fc, 3), ml.ml_cell_get(Gc, 1)), ml.ml_times(ml.ml_cell_get(Fc, 1), ml.ml_cell_get(Gc, 3))), ml.ml_sub(ml.ml_times(ml.ml_cell_get(Fc, 1), ml.ml_cell_get(Gc, 2)), ml.ml_times(ml.ml_cell_get(Fc, 2), ml.ml_cell_get(Gc, 1))))
    else:
        ml.error('CHEBFUN:CHEBFUN2V:cross:components', 'CHEBFUN2V objects must be both 2- or 3-vectors.')
    return H
