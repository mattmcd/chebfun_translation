"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@singfun/mat2cell.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mat2cell(f: Any = _UNSET, M: Any = _UNSET, N: Any = _UNSET) -> Any:
    g = ml.ml_empty()
    g = ml.ml_cell((f,))
    return g
