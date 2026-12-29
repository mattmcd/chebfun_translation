"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfunv/curl.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
diskfunv = LazySymbol('chebfun_nd.translated.diskfunv._class', 'diskfunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def curl(F: Any = _UNSET) -> Any:
    if ml.ml_bool(ml.isempty(F)):
        F = diskfunv()
        return F
    Fc = ml.ml_getfield(F, 'components')
    F = ml.ml_sub(ml.diff(ml.ml_cell_get(Fc, 2), 1, 1), ml.diff(ml.ml_cell_get(Fc, 1), 2, 1))
    return F
