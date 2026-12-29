"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3t/fold.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def fold(A: Any = _UNSET, sizeT: Any = _UNSET, rowDims: Any = _UNSET, colDims: Any = _UNSET) -> Any:
    if sizeT is not _UNSET:
        sizeT = ml.ml_copy(sizeT)
    T = ml.ml_empty()
    sizeT = ml.ml_set_cow(sizeT, 1, ml.ml_colon(ml.ml_add(ml.ml_end(sizeT, 0, 1), 1), 2))
    dim = ml.numel(sizeT)
    rowDims = ml.ml_get(rowDims, ml.ml_le(rowDims, dim))
    colDims = ml.ml_get(colDims, ml.ml_le(colDims, dim))
    T = ml.reshape(A, ml.ml_get(sizeT, ml.ml_horzcat(rowDims, colDims)))
    T = ml.ipermute(T, ml.ml_horzcat(rowDims, colDims))
    return T
