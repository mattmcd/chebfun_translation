"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefunv/divergence.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def divergence(F: Any = _UNSET) -> Any:
    div = ml.ml_empty()
    if ml.ml_bool(ml.isempty(F)):
        div = spherefun()
        return div
    Fc = ml.ml_getfield(F, 'components')
    div = ml.ml_add(ml.ml_add(ml.diff(ml.ml_cell_get(Fc, 1), 1), ml.diff(ml.ml_cell_get(Fc, 2), 2)), ml.diff(ml.ml_cell_get(Fc, 3), 3))
    return div
