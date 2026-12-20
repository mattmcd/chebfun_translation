"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/extractColumns.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def extractColumns(F: Any = _UNSET, colIdx: Any = _UNSET) -> Any:
    if F is not _UNSET:
        F = ml.ml_copy(F)
    numCols = ml.ml_dispatch('numColumns', F)
    if ml.ml_bool(ml.isempty(F)):
        return F
    elif ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isnumeric(colIdx))) and ml.ml_bool(ml.strcmp(colIdx, ':')))):
        return F
    elif ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.numel(colIdx), ml.numel(numCols))) and ml.ml_bool(ml.all(ml.ml_eq(colIdx, ml.ml_colon(1, numCols)))))):
        return F
    elif ml.ml_bool(ml.ml_gt(ml.max(colIdx), numCols)):
        ml.error('CHEBFUN:CHEBFUN:extractColumns:dimensions', 'Index exceeds CHEBFUN dimensions.')
    if ml.ml_bool(ml.ml_gt(ml.numel(F), 1)):
        F = ml.ml_get(F, colIdx)
    else:
        for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(F, 'funs')))):
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(F, 'funs'), ml.ml_dispatch('extractColumns', ml.ml_cell_get(ml.ml_getfield(F, 'funs', False), k), colIdx), k)
            F = ml.ml_setfield(F, 'funs', _nested_tmp)
        F = ml.ml_setfield(F, 'pointValues', ml.ml_get(ml.ml_getfield(F, 'pointValues', False), ml.ML_COLON, colIdx))
    return F
