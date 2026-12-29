"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefun/get.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def get(f: Any = _UNSET, propName: Any = _UNSET) -> Any:
    val = ml.ml_empty()
    if ml.ml_bool(ml.ml_gt(ml.numel(f), 1)):
        val = ml.cell(ml.numel(f))
        for k in ml.ml_iter(ml.ml_colon(1, ml.numel(f))):
            val = ml.ml_cell_set(val, ml.get(ml.ml_get(f, k), propName), k)
        return val
    _switch_val = propName
    if ml.ml_switch_match(_switch_val, 'domain'):
        val = ml.ml_getfield(f, 'domain')
    elif ml.ml_switch_match(_switch_val, 'cols'):
        val = ml.ml_getfield(f, 'cols')
    elif ml.ml_switch_match(_switch_val, 'rows'):
        val = ml.ml_getfield(f, 'rows')
    elif ml.ml_switch_match(_switch_val, 'pivotValues'):
        val = ml.ml_getfield(f, 'pivotValues')
    elif ml.ml_switch_match(_switch_val, 'pivotLocations'):
        val = ml.ml_getfield(f, 'pivotLocations')
    elif ml.ml_switch_match(_switch_val, 'blockDiag'):
        val = ml.ml_getfield(f, 'blockDiag')
    elif ml.ml_switch_match(_switch_val, 'idxPlus'):
        val = ml.ml_getfield(f, 'idxPlus')
    elif ml.ml_switch_match(_switch_val, 'idxMinus'):
        val = ml.ml_getfield(f, 'idxMinus')
    elif ml.ml_switch_match(_switch_val, 'nonZeroPoles'):
        val = ml.ml_getfield(f, 'nonZeroPoles')
    else:
        ml.error('CHEBFUN:SPHEREFUN:get:propName', ml.ml_horzcat(propName, ' is not a valid SPHEREFUN property.'))
    return val
