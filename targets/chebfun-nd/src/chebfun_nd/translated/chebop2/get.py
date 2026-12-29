"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop2/get.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def get(f: Any = _UNSET, propName: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    if ml.ml_bool(ml.ml_gt(ml.numel(f), 1)):
        out = ml.cell(ml.numel(f))
        for k in ml.ml_iter(ml.ml_colon(1, ml.numel(f))):
            out = ml.ml_cell_set(out, ml.get(ml.ml_get(f, k), propName), k)
        return out
    _switch_val = propName
    if ml.ml_switch_match(_switch_val, ml.fieldnames(f)):
        out = ml.ml_getfield(f, str(propName))
    else:
        ml.error('CHEBFUN:CHEBOP2:get:propName', ml.ml_horzcat(propName, ' is not a valid chebop2 property.'))
    return out
