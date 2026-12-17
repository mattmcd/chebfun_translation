"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebmatrix/isempty.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def isempty(L: Any = _UNSET) -> Any:
    t = ml.ml_empty()
    t = ml.isempty(ml.ml_getfield(L, 'blocks'))
    return t
