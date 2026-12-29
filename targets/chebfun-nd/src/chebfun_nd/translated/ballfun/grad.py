"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfun/grad.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def grad(f: Any = _UNSET) -> Any:
    v = ml.ml_empty()
    v = ml.ml_dispatch('gradient', f)
    return v
