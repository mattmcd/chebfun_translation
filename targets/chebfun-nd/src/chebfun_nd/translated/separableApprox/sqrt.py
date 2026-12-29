"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/sqrt.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def sqrt(f: Any = _UNSET) -> Any:
    if ml.ml_bool(ml.isempty(f)):
        return f
    if ml.ml_bool(ml.isreal(f)):
        bool = ml.ml_dispatch('singleSignTest', f)
        if ml.ml_bool(ml.ml_not(bool)):
            ml.error('CHEBFUN:SEPARABLEAPPROX:sqrt:notSmooth', 'Sign change detected. Unable to represent the result.')
    f = ml.compose(f, ml.sqrt)
    return f
