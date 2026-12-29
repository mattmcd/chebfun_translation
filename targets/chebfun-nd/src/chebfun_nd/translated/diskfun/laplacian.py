"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfun/laplacian.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def laplacian(f: Any = _UNSET) -> Any:
    f = ml.ml_add(ml.diff(f, 1, 2), ml.diff(f, 2, 2))
    return f
