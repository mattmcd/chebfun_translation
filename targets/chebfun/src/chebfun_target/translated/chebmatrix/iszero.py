"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebmatrix/iszero.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def iszero(f: Any = _UNSET) -> Any:
    isz = ml.ml_empty()
    fBlocks = ml.ml_getfield(f, 'blocks')
    isz = ml.zeros(ml.size(fBlocks))
    for j in ml.ml_iter(ml.ml_colon(1, ml.numel(fBlocks))):
        if ml.ml_bool(ml.isa(ml.ml_cell_get(fBlocks, j), 'linBlock')):
            isz = ml.ml_set_cow(isz, ml.ml_getfield(ml.ml_cell_get(fBlocks, j), 'iszero'), j)
    return isz
