"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@singfun/cell2mat.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def cell2mat(f: Any = _UNSET) -> Any:
    g = ml.ml_empty()
    ml.error('CHEBFUN:SINGFUN:cell2mat:notPossible', 'SINGFUN does not support array-valued objects')
    return g
