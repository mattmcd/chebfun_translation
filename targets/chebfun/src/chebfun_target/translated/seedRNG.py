"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/seedRNG.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def seedRNG(s: Any = _UNSET) -> Any:
    if ml.ml_bool(ml.verLessThan('matlab', '7.12')):
        ml.rand('seed', s)
        ml.randn('seed', s)
    else:
        ml.rng('default')
        ml.rng(s)
    return None
