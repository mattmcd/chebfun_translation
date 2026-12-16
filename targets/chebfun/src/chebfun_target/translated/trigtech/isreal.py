"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/isreal.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def isreal(f: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    out = ml.all(ml.ml_getfield(f, 'isReal'))
    return out
