"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@deltafun/ctranspose.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def ctranspose(f: Any = _UNSET) -> Any:
    ml.error('CHEBFUN:DELTAFUN:ctranspose:notPossible', 'DELTAFUN objects are not transposable.')
    return f
