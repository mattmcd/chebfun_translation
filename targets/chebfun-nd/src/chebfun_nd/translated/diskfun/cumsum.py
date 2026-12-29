"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfun/cumsum.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def cumsum(f: Any = _UNSET, dim: Any = _UNSET) -> Any:
    ml.error('CHEBFUN:DISKFUN:CUMSUM:fail', 'The indefinite integral is not defined for a diskfun.')
    return f
