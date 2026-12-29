"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/uminus.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def uminus(F: Any = _UNSET) -> Any:
    if F is not _UNSET:
        F = ml.ml_copy(F)
    F = ml.ml_setfield(F, 'pivotValues', ml.ml_neg(ml.ml_getfield(F, 'pivotValues')))
    return F
