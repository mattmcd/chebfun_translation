"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/biharm.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def biharm(f: Any = _UNSET) -> Any:
    B = ml.ml_empty()
    B = ml.ml_dispatch('biharmonic', f)
    return B
