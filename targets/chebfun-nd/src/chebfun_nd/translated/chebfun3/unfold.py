"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/unfold.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def unfold(T: Any = _UNSET, rowDims: Any = _UNSET, colDims: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (T, rowDims, colDims) if _a is not _UNSET])
    A = ml.ml_empty()
    sizeT = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 3)):
        rowDims = ml.ml_get(rowDims, ml.ml_le(rowDims, ml.ndims(T)))
        colDims = ml.ml_get(colDims, ml.ml_le(colDims, ml.ndims(T)))
    elif ml.ml_bool(ml.ml_eq(_nargin, 2)):
        colDims = ml.setdiff(ml.ml_colon(1, ml.ndims(T)), rowDims)
    else:
        ml.error('CHEBFUN:CHEBFUN3:unfold', 'COL_DIMS must be a positive integer vector without duplicate entries.')
    sizeT = ml.size(T)
    if ml.ml_bool(ml.ml_lt(ml.ndims(T), 3)):
        sizeT = ml.ml_set_cow(sizeT, 1, 3)
    T = ml.permute(T, ml.ml_horzcat(rowDims, colDims))
    A = ml.reshape(T, ml.prod(ml.ml_get(sizeT, rowDims)), ml.prod(ml.ml_get(sizeT, colDims)))
    return A
