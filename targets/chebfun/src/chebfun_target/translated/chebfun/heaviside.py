"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/heaviside.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def heaviside(f: Any = _UNSET) -> Any:
    h = ml.ml_empty()
    h = ml.ml_mtimes(0.5, ml.ml_add(ml.sign(f), 1))
    return h
