"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/normalizeRowsAndCols.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def normalizeRowsAndCols(F: Any = _UNSET, p: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (F, p) if _a is not _UNSET])
    if F is not _UNSET:
        F = ml.ml_copy(F)
    colNorms = ml.ml_empty()
    rowNorms = ml.ml_empty()
    numCols = ml.ml_dispatch('numColumns', ml.ml_getfield(F, 'cols'))
    colNorms = ml.zeros(1, numCols)
    rowNorms = ml.zeros(1, numCols)
    if ml.ml_bool(ml.ml_lt(_nargin, 2)):
        p = 2
    for k in ml.ml_iter(ml.ml_colon(1, numCols)):
        colNorms = ml.ml_set_cow(colNorms, ml.norm(ml.ml_get(ml.ml_getfield(F, 'cols', False), ml.ML_COLON, k), p), k)
        rowNorms = ml.ml_set_cow(rowNorms, ml.norm(ml.ml_get(ml.ml_getfield(F, 'rows', False), ml.ML_COLON, k), p), k)
    F = ml.ml_setfield(F, 'cols', ml.ml_rdivide(ml.ml_getfield(F, 'cols'), colNorms))
    F = ml.ml_setfield(F, 'rows', ml.ml_rdivide(ml.ml_getfield(F, 'rows'), rowNorms))
    F = ml.ml_setfield(F, 'pivotValues', ml.ml_rdivide(ml.ml_rdivide(ml.ml_transpose(ml.ml_get(ml.ml_getfield(F, 'pivotValues', False), ml.ML_COLON)), colNorms), rowNorms))
    return F
