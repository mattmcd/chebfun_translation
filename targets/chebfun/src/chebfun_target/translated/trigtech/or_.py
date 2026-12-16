"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/or.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def or_(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    arbitraryPoint = 0.1273881594
    f = ml.ml_setfield(f, 'coeffs', ml.ml_or(ml.feval(f, arbitraryPoint), ml.feval(g, arbitraryPoint)))
    f = ml.ml_setfield(f, 'isReal', ml.ml_true(1, ml.size(ml.ml_getfield(f, 'coeffs'), 2)))
    return f
