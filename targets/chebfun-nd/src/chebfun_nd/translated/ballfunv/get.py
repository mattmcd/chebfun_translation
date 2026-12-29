"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfunv/get.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def get(F: Any = _UNSET, propName: Any = _UNSET) -> Any:
    val = ml.ml_empty()
    _switch_val = propName
    if ml.ml_switch_match(_switch_val, 'comp'):
        val = ml.ml_getfield(F, 'comp')
    elif ml.ml_switch_match(_switch_val, 'components'):
        val = ml.ml_getfield(F, 'comp')
    else:
        ml.error('CHEBFUN:BALLFUNV:get:propName', ml.ml_horzcat(propName, ' is not a valid BALLFUNV property.'))
    return val
