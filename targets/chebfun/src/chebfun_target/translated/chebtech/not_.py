"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/not.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def not_(f: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    f = ml.ml_setfield(f, 'coeffs', ml.ml_not(ml.any(ml.ml_getfield(f, 'coeffs'), 1)))
    return f
