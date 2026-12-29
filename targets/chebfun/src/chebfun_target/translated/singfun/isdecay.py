"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@singfun/isdecay.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def isdecay(f: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    out = ml.ml_dispatch('isdecay', ml.ml_getfield(f, 'smoothPart'))
    if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.ml_get(out, 1))) and ml.ml_bool(ml.ml_gt(ml.ml_get(ml.ml_getfield(f, 'exponents', False), 1), 1)))):
        out = ml.ml_set_cow(out, 1, 1)
    if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.ml_get(out, 2))) and ml.ml_bool(ml.ml_gt(ml.ml_get(ml.ml_getfield(f, 'exponents', False), 2), 1)))):
        out = ml.ml_set_cow(out, 1, 2)
    return out
