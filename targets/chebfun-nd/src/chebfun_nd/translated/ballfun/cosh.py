"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfun/cosh.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def cosh(f: Any = _UNSET) -> Any:
    g = ml.ml_empty()
    g = ml.compose(f, ml.cosh)
    return g
