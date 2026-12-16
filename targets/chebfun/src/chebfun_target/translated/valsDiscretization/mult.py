"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@valsDiscretization/mult.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mult(disc: Any = _UNSET, f: Any = _UNSET) -> Any:
    F = ml.ml_empty()
    F = ml.diag(ml.ml_dispatch('toValues', disc, f))
    return F
