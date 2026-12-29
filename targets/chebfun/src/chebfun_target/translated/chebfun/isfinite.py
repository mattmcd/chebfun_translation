"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/isfinite.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def isfinite(F: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    out = ml.zeros(1, ml.numel(F))
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(F))):
        out = ml.ml_set_cow(out, columnIsfinite(ml.ml_get(F, k)), k)
    out = ml.any(out)
    return out

def columnIsfinite(f: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    if ml.ml_bool(ml.any(ml.ml_not(ml.isfinite(ml.ml_get(ml.ml_getfield(f, 'pointValues', False), ml.ML_COLON))))):
        out = ml.false
        return out
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(f, 'funs')))):
        if ml.ml_bool(ml.ml_not(ml.isfinite(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), k)))):
            out = ml.false
            return out
    out = ml.true
    return out
