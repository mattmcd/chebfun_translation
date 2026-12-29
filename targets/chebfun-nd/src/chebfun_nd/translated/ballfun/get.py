"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfun/get.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def get(f: Any = _UNSET, propName: Any = _UNSET) -> Any:
    val = ml.ml_empty()
    _switch_val = propName
    if ml.ml_switch_match(_switch_val, 'coeffs'):
        val = ml.ml_getfield(f, 'coeffs')
    elif ml.ml_switch_match(_switch_val, 'isReal'):
        val = ml.ml_getfield(f, 'isReal')
    elif ml.ml_switch_match(_switch_val, 'domain'):
        val = ml.ml_getfield(f, 'domain')
    else:
        ml.error('CHEBFUN:BALLFUN:get:propName', ml.ml_horzcat(propName, ' is not a valid BALLFUN property.'))
    return val
