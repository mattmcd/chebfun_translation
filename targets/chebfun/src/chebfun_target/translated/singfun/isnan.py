"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@singfun/isnan.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def isnan(f: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    out = (ml.ml_bool(ml.isnan(ml.ml_getfield(f, 'smoothPart'))) or ml.ml_bool(ml.any(ml.isnan(ml.feval(f, ml.ml_vertcat(ml.ml_neg(1), 1))))))
    return out
