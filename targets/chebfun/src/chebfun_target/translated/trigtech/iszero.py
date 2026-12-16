"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/iszero.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def iszero(f: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    out = ml.ml_not(ml.any(ml.ml_getfield(f, 'values'), 1))
    if ml.ml_bool(ml.any(out)):
        out = ml.ml_and(out, ml.ml_not(ml.any(ml.isnan(ml.ml_getfield(f, 'values')), 1)))
        return out
    return out
