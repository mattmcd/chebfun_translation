"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/isinf.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def isinf(f: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    out = ml.any(ml.isinf(ml.ml_get(ml.ml_getfield(f, 'values', False), ml.ML_COLON)))
    return out
