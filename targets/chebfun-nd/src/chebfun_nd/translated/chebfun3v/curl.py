"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3v/curl.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3v = LazySymbol('chebfun_nd.translated.chebfun3v._class', 'chebfun3v')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def curl(F: Any = _UNSET) -> Any:
    if ml.ml_bool(ml.isempty(F)):
        F = chebfun3v()
        return F
    Fc = ml.ml_getfield(F, 'components')
    if ml.ml_bool(ml.ml_eq(ml.ml_getfield(F, 'nComponents'), 3)):
        F = ml.ml_vertcat(ml.ml_sub(ml.diff(ml.ml_cell_get(Fc, 3), 1, 2), ml.diff(ml.ml_cell_get(Fc, 2), 1, 3)), ml.ml_sub(ml.diff(ml.ml_cell_get(Fc, 1), 1, 3), ml.diff(ml.ml_cell_get(Fc, 3), 1, 1)), ml.ml_sub(ml.diff(ml.ml_cell_get(Fc, 2), 1, 1), ml.diff(ml.ml_cell_get(Fc, 1), 1, 2)))
    else:
        ml.error('CHEBFUN:CHEBFUN3V:curl:notSupported', 'Defined only for CHEBFUN3V objects with three components.')
    return F
