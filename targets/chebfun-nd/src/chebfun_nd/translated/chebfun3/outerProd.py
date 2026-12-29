"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/outerProd.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
_root_outerProd = LazySymbol('chebfun_nd.translated.outerProd', 'outerProd')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def outerProd(A: Any = _UNSET, B: Any = _UNSET) -> Any:
    T = ml.ml_empty()
    sizeA = ml.ml_empty()
    sizeB = ml.ml_empty()
    size_T = ml.ml_empty()
    ndimsA = ml.ndims(A)
    ndimsB = ml.ndims(B)
    sizeA = ml.size(A)
    sizeA = ml.ml_set_cow(sizeA, 1, ml.ml_colon(ml.ml_add(ml.ml_end(sizeA, 0, 1), 1), ndimsA))
    sizeB = ml.size(B)
    sizeB = ml.ml_set_cow(sizeB, 1, ml.ml_colon(ml.ml_add(ml.ml_end(sizeB, 0, 1), 1), ndimsB))
    vecA = ml.ml_get(A, ml.ML_COLON)
    vecB = ml.ml_get(B, ml.ML_COLON)
    T_mat = ml.ml_mtimes(vecA, ml.ml_transpose(vecB))
    size_T = ml.ml_horzcat(sizeA, sizeB)
    size_T = ml.ml_set_cow(size_T, 1, ml.ml_colon(ml.ml_add(ml.ml_end(size_T, 0, 1), 1), 2))
    T = chebfun3.fold(T_mat, size_T, ml.ml_colon(1, 2), ml.ml_colon(3, ml.numel(size_T)))
    return T
