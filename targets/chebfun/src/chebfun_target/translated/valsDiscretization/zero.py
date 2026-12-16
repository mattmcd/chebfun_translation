"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@valsDiscretization/zero.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def zero(disc: Any = _UNSET) -> Any:
    Z = ml.ml_empty()
    n = ml.ml_getfield(disc, 'dimension')
    Z = ml.zeros(1, ml.sum(n))
    return Z
