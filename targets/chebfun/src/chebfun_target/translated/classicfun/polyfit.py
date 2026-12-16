"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@classicfun/polyfit.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def polyfit(y: Any = _UNSET, n: Any = _UNSET) -> Any:
    if y is not _UNSET:
        y = ml.ml_copy(y)
    y = ml.ml_setfield(y, 'onefun', ml.polyfit(ml.ml_getfield(y, 'onefun'), n))
    return y
