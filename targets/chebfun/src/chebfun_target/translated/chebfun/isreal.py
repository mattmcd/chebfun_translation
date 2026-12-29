"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/isreal.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def isreal(F: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    out = ml.zeros(1, ml.numel(F))
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(F))):
        out = ml.ml_set_cow(out, columnIsreal(ml.ml_get(F, k)), k)
    out = ml.all(out)
    return out

def columnIsreal(f: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    out = ml.isreal(ml.ml_getfield(f, 'pointValues'))
    if ml.ml_bool(ml.ml_not(out)):
        return out
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(f, 'funs')))):
        out = ml.isreal(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), k))
        if ml.ml_bool(ml.ml_not(out)):
            return out
    return out
