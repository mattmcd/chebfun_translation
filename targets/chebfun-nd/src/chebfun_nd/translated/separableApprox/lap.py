"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/lap.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def lap(f: Any = _UNSET) -> Any:
    L = ml.ml_empty()
    L = ml.ml_dispatch('laplacian', f)
    return L
