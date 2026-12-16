"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/normest.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def normest(f: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    for j in ml.ml_iter(ml.ml_colon(1, ml.numel(f))):
        out = 0
        for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(ml.ml_get(f, j), 'funs')))):
            out = ml.ml_add(out, ml.ml_dispatch('normest', ml.ml_cell_get(ml.ml_getfield(ml.ml_get(f, j), 'funs', False), k)))
    return out
