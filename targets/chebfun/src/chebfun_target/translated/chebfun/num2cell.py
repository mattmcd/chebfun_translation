"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/num2cell.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def num2cell(f: Any = _UNSET) -> Any:
    g = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        g = ml.ml_cell((f,))
        return g
    numCols = ml.ml_dispatch('numColumns', f)
    if ml.ml_bool(ml.ml_getfield(ml.ml_get(f, 1), 'isTransposed')):
        g = ml.mat2cell(f, ml.ones(1, numCols), 1)
    else:
        g = ml.mat2cell(f, 1, ml.ones(1, numCols))
    return g
