"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/isempty.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def isempty(f: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.numel(f), 1)) or ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.numel(ml.ml_getfield(f, 'funs')), 0)) and ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), 1)))))))):
        out = ml.false
    else:
        out = ml.true
    return out
