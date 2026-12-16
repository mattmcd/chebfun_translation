"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/ishappy.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def ishappy(f: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    for j in ml.ml_iter(ml.ml_colon(1, ml.numel(f))):
        for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(ml.ml_get(f, j), 'funs')))):
            out = ml.all(ml.get(ml.ml_cell_get(ml.ml_getfield(ml.ml_get(f, j), 'funs', False), k), 'ishappy'))
            if ml.ml_bool(ml.ml_not(out)):
                return out
    return out
