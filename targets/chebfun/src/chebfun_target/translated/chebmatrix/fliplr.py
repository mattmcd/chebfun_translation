"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebmatrix/fliplr.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def fliplr(F: Any = _UNSET) -> Any:
    if F is not _UNSET:
        F = ml.ml_copy(F)
    F = ml.ml_setfield(F, 'blocks', ml.fliplr(ml.ml_getfield(F, 'blocks')))
    return F
