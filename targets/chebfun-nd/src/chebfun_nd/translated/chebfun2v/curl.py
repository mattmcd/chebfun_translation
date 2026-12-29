"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2v/curl.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2v = LazySymbol('chebfun_nd.translated.chebfun2v._class', 'chebfun2v')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def curl(F: Any = _UNSET) -> Any:
    if ml.ml_bool(ml.isempty(F)):
        F = chebfun2v()
        return F
    Fc = ml.ml_getfield(F, 'components')
    if ml.ml_bool(ml.ml_eq(ml.ml_getfield(F, 'nComponents'), 2)):
        F = ml.ml_sub(ml.diff(ml.ml_cell_get(Fc, 2), 1, 2), ml.diff(ml.ml_cell_get(Fc, 1), 1, 1))
    else:
        F = ml.ml_vertcat(ml.diff(ml.ml_cell_get(Fc, 3), 1, 1), ml.ml_neg(ml.diff(ml.ml_cell_get(Fc, 3), 1, 2)), ml.ml_sub(ml.diff(ml.ml_cell_get(Fc, 2), 1, 2), ml.diff(ml.ml_cell_get(Fc, 1), 1, 1)))
    return F
