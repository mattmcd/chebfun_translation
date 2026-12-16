"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@singfun/issmooth.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def issmooth(f: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    out = (ml.ml_bool(ml.all(ml.ml_eq(ml.ml_getfield(f, 'exponents'), 0))) or ml.ml_bool(ml.all(ml.ml_dispatch('iszero', ml.ml_getfield(f, 'smoothPart')))))
    return out
