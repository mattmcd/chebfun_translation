"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/biharmonic.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def biharmonic(f: Any = _UNSET) -> Any:
    B = ml.ml_empty()
    B = ml.ml_add(ml.ml_add(ml.diff(f, 4, 2), ml.diff(f, 4, 1)), ml.ml_mtimes(2, ml.diff(ml.diff(f, 2, 1), 2, 2)))
    return B
