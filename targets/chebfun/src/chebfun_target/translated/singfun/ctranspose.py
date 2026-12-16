"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@singfun/ctranspose.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def ctranspose(f: Any = _UNSET) -> Any:
    ml.error('CHEBFUN:SINGFUN:ctranspose:notPossible', 'SINGFUN objects are not transposable.')
    return f
