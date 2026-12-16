"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@singfun/extractColumns.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def extractColumns(f: Any = _UNSET, colIdx: Any = _UNSET) -> Any:
    if ml.ml_bool((ml.ml_bool(ml.ml_ne(ml.numel(colIdx), 1)) or ml.ml_bool(ml.ml_ne(colIdx, 1)))):
        ml.error('CHEBFUN:SINGFUN:extractColumns:dim', 'Index exceeds matrix dimensions.')
    return f
