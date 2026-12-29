"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3t/txm.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3t = LazySymbol('chebfun_nd.translated.chebfun3t._class', 'chebfun3t')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def txm(T: Any = _UNSET, A: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    size_T = ml.ml_empty()
    contractionMode = ml.ml_cell_get(varargin, 1)
    dim = ml.max(ml.ndims(T), ml.max(contractionMode))
    size_T = ml.size(T)
    size_T = ml.ml_set_cow(size_T, 1, ml.ml_colon(ml.ml_add(ml.ml_end(size_T, 0, 1), 1), dim))
    unContractedModes = ml.ml_horzcat(ml.ml_colon(1, ml.ml_sub(contractionMode, 1)), ml.ml_colon(ml.ml_add(contractionMode, 1), dim))
    if ml.ml_bool(ml.ml_eq(contractionMode, 1)):
        T_mat = chebfun3t.unfold(T, contractionMode, unContractedModes)
    else:
        T_mat = chebfun3t.unfold(T, unContractedModes, contractionMode)
    if ml.ml_bool(ml.ml_ne(ml.size(A, 2), ml.ml_get(size_T, contractionMode))):
        ml.error('CHEBFUN:CHEBFUN3:txm', 'Tensor-matrix dimensions do not agree')
    if ml.ml_bool(ml.ml_eq(contractionMode, 1)):
        T_mat = ml.ml_mtimes(A, T_mat)
    else:
        T_mat = ml.ml_mtimes(T_mat, ml.ml_transpose(A))
    if ml.ml_bool(ml.ml_eq(contractionMode, 1)):
        size_T = ml.ml_set_cow(size_T, ml.size(T_mat, 1), contractionMode)
    else:
        size_T = ml.ml_set_cow(size_T, ml.size(T_mat, 2), contractionMode)
    if ml.ml_bool(ml.ml_eq(contractionMode, 1)):
        T = chebfun3t.fold(T_mat, size_T, contractionMode, unContractedModes)
    else:
        T = chebfun3t.fold(T_mat, size_T, unContractedModes, contractionMode)
    return T
