"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@valsDiscretization/eye.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def eye(disc: Any = _UNSET) -> Any:
    I = ml.ml_empty()
    n = ml.ml_getfield(disc, 'dimension')
    I = ml.eye(ml.sum(n))
    return I
