"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfunv/minus.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def minus(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    h = ml.ml_empty()
    h = ml.ml_add(f, ml.ml_neg(g))
    return h
