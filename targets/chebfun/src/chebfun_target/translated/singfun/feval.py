"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@singfun/feval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def feval(f: Any = _UNSET, x: Any = _UNSET) -> Any:
    val = ml.ml_empty()
    val = ml.feval(ml.ml_getfield(f, 'smoothPart'), x)
    if ml.ml_bool(ml.ml_get(ml.ml_getfield(f, 'exponents', False), 1)):
        val = ml.ml_times(val, ml.ml_power(ml.ml_add(1, x), ml.ml_get(ml.ml_getfield(f, 'exponents', False), 1)))
    if ml.ml_bool(ml.ml_get(ml.ml_getfield(f, 'exponents', False), 2)):
        val = ml.ml_times(val, ml.ml_power(ml.ml_sub(1, x), ml.ml_get(ml.ml_getfield(f, 'exponents', False), 2)))
    return val
