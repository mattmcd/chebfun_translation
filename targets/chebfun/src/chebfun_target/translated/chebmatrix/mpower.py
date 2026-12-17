"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebmatrix/mpower.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mpower(A: Any = _UNSET, pow: Any = _UNSET) -> Any:
    B = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.ml_ne(pow, ml.round(pow))) or ml.ml_bool(ml.ml_lt(pow, 0)))):
        ml.error('CHEBFUN:CHEBMATRIX:power:badPower', 'Power must be a positive integer.')
    B = ml.ml_dispatch('identity', A)
    for i in ml.ml_iter(ml.ml_colon(1, pow)):
        B = ml.ml_mtimes(B, A)
    return B
