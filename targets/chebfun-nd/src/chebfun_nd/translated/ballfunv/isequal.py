"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfunv/isequal.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def isequal(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    b = ml.ml_empty()
    b = ml.ml_dispatch('iszero', ml.ml_sub(f, g))
    return b
