"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebmatrix/blockClasses.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def blockClasses(L: Any = _UNSET) -> Any:
    t = ml.ml_empty()
    t = ml.cellfun(ml.class_, ml.ml_getfield(L, 'blocks'), 'uniform', ml.false)
    return t
