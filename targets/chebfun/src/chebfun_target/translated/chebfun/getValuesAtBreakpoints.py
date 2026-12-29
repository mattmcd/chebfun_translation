"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/getValuesAtBreakpoints.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def getValuesAtBreakpoints(funs: Any = _UNSET, ends: Any = _UNSET, op: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (funs, ends, op) if _a is not _UNSET])
    vals = ml.ml_empty()
    numFuns = ml.numel(funs)
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(numFuns, 1)) and ml.ml_bool(ml.isempty(ml.ml_cell_get(funs, 1))))):
        vals = ml.ml_empty()
        return vals
    numCols = ml.size(ml.ml_cell_get(funs, 1), 2)
    vals = ml.zeros(ml.ml_add(numFuns, 1), numCols)
    if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 3)) or ml.ml_bool(ml.isnumeric(op)))) or ml.ml_bool(ml.iscell(op)))):
        vals = ml.ml_set_cow(vals, ml.ml_dispatch('lval', ml.ml_cell_get(funs, 1)), 1, ml.ML_COLON)
        for k in ml.ml_iter(ml.ml_colon(2, numFuns)):
            vals = ml.ml_set_cow(vals, ml.ml_mrdivide(ml.ml_add(ml.ml_dispatch('rval', ml.ml_cell_get(funs, ml.ml_sub(k, 1))), ml.ml_dispatch('lval', ml.ml_cell_get(funs, k))), 2), k, ml.ML_COLON)
        vals = ml.ml_set_cow(vals, ml.ml_dispatch('rval', ml.ml_cell_get(funs, numFuns)), ml.ml_add(numFuns, 1), ml.ML_COLON)
    else:
        vals = ml.ml_set_cow(vals, ml.feval(op, ml.ml_transpose(ends)), ml.ml_colon(1, ml.ml_add(numFuns, 1)), ml.ML_COLON)
        mask = ml.isnan(ml.ml_get(vals, ml.ml_colon(1, ml.ml_add(numFuns, 1)), ml.ML_COLON))
        if ml.ml_bool(ml.any(ml.ml_get(mask, 1, ml.ML_COLON))):
            lvals = ml.ml_dispatch('lval', ml.ml_cell_get(funs, 1))
            vals = ml.ml_set_cow(vals, ml.ml_get(lvals, ml.ml_get(mask, 1, ml.ML_COLON)), 1, ml.ml_get(mask, 1, ml.ML_COLON))
        for k in ml.ml_iter(ml.ml_colon(2, numFuns)):
            if ml.ml_bool(ml.any(ml.ml_get(mask, k, ml.ML_COLON))):
                lrvals = ml.ml_mrdivide(ml.ml_add(ml.ml_dispatch('rval', ml.ml_cell_get(funs, ml.ml_sub(k, 1))), ml.ml_dispatch('lval', ml.ml_cell_get(funs, k))), 2)
                vals = ml.ml_set_cow(vals, ml.ml_get(lrvals, ml.ml_get(mask, k, ml.ML_COLON)), k, ml.ml_get(mask, k, ml.ML_COLON))
        if ml.ml_bool(ml.any(ml.ml_get(mask, ml.ml_add(numFuns, 1), ml.ML_COLON))):
            rvals = ml.ml_dispatch('rval', ml.ml_cell_get(funs, numFuns))
            vals = ml.ml_set_cow(vals, ml.ml_get(rvals, ml.ml_get(mask, ml.ml_add(numFuns, 1), ml.ML_COLON)), ml.ml_add(numFuns, 1), ml.ml_get(mask, ml.ml_add(numFuns, 1), ml.ML_COLON))
    return vals
