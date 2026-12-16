"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/numColumns.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def numColumns(f: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        out = 0
    elif ml.ml_bool(ml.ml_eq(ml.numel(f), 1)):
        out = ml.size(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), 1), 2)
    else:
        out = ml.numel(f)
    return out
