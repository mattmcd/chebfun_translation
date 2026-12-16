"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@valsDiscretization/scale.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def scale(disc: Any = _UNSET, uFun: Any = _UNSET) -> Any:
    scl = ml.ml_empty()
    scl = ml.max(ml.cellfun((lambda v: ml.max(ml.abs(v))), uFun))
    return scl
