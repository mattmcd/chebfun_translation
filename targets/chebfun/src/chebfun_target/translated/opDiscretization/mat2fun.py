"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@opDiscretization/mat2fun.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mat2fun(disc: Any = _UNSET, values: Any = _UNSET, cutoff: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (disc, values, cutoff) if _a is not _UNSET])
    f = ml.ml_empty()
    componentLength = ml.ml_empty()
    n = ml.ml_getfield(disc, 'dimension')
    isFun = ml.ml_getfield(ml.ml_getfield(disc, 'source'), 'isFunVariable')
    numVar = ml.length(isFun)
    if ml.ml_bool(ml.iscell(values)):
        values = ml.cell2mat(values)
    componentLength = ml.ones(1, numVar)
    componentLength = ml.ml_set_cow(componentLength, ml.sum(n), isFun)
    values = ml.mat2cell(values, componentLength, ml.size(values, 2))
    f = ml.cell(numVar, 1)
    for j in ml.ml_iter(ml.ml_colon(1, numVar)):
        if ml.ml_bool((ml.ml_bool(ml.ml_get(isFun, j)) and ml.ml_bool(ml.ml_eq(_nargin, 3)))):
            f = ml.ml_cell_set(f, ml.ml_dispatch('toFunctionOut', disc, ml.ml_cell_get(values, j), cutoff), j)
        elif ml.ml_bool(ml.ml_get(isFun, j)):
            f = ml.ml_cell_set(f, ml.ml_dispatch('toFunctionOut', disc, ml.ml_cell_get(values, j)), j)
        else:
            f = ml.ml_cell_set(f, ml.ml_cell_get(values, j), j)
    return f
