"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2v/get.m via matlab-backends (NumPy)."""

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
    if ml.ml_switch_match(_switch_val, 'components'):
        val = ml.ml_getfield(f, 'components')
    elif ml.ml_switch_match(_switch_val, 'nComponents'):
        val = ml.ml_getfield(f, 'nComponents')
    elif ml.ml_switch_match(_switch_val, 'isTransposed'):
        val = ml.ml_getfield(f, 'isTransposed')
    else:
        ml.error('CHEBFUN:CHEBFUN2V:get:propName', ml.ml_horzcat(propName, ' is not a valid CHEBFUN2V property.'))
    return val
