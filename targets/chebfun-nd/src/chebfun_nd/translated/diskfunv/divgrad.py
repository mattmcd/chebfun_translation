"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfunv/divgrad.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def divgrad(F: Any = _UNSET) -> Any:
    G = ml.ml_empty()
    if ml.ml_bool(ml.isempty(F)):
        G = diskfun()
        return G
    Fc = ml.ml_getfield(F, 'components')
    G = ml.ml_add(ml.diff(ml.ml_cell_get(Fc, 1), 1, 2), ml.diff(ml.ml_cell_get(Fc, 2), 2, 2))
    return G
