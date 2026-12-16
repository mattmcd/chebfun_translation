"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/and.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def and_(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    arbitraryPoint = 0.1273881594
    f = ml.ml_setfield(f, 'coeffs', ml.ml_and(ml.feval(f, arbitraryPoint), ml.feval(g, arbitraryPoint)))
    return f
