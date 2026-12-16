"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@classicfun/isfinite.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def isfinite(f: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    out = ml.isfinite(ml.ml_getfield(f, 'onefun'))
    return out
