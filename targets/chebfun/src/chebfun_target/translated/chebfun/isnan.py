"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/isnan.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def isnan(F: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    out = ml.false
    if ml.ml_bool(ml.isempty(F)):
        return out
    out = ml.zeros(1, ml.numel(F))
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(F))):
        out = ml.ml_set_cow(out, columnIsnan(F), k)
    out = ml.any(out)
    return out

def columnIsnan(f: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    out = ml.false
    if ml.ml_bool(ml.any(ml.isnan(ml.ml_get(ml.ml_getfield(f, 'pointValues', False), ml.ML_COLON)))):
        out = ml.true
        return out
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(f, 'funs')))):
        if ml.ml_bool(ml.isnan(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), k))):
            out = ml.true
            return out
    return out
