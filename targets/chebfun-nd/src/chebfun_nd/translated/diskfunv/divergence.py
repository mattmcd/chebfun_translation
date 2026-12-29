"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfunv/divergence.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def divergence(F: Any = _UNSET) -> Any:
    div = ml.ml_empty()
    if ml.ml_bool(ml.isempty(F)):
        div = diskfun()
        return div
    Fc = ml.ml_getfield(F, 'components')
    div = ml.ml_add(ml.diff(ml.ml_cell_get(Fc, 1), 1), ml.diff(ml.ml_cell_get(Fc, 2), 2))
    return div
