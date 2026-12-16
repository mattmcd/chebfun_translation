"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/imag.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def imag(f: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    f = ml.ml_setfield(f, 'coeffs', ml.imag(ml.ml_getfield(f, 'coeffs')))
    if ml.ml_bool(ml.ml_not(ml.any(ml.ml_get(ml.ml_getfield(f, 'coeffs', False), ml.ML_COLON)))):
        f = f.make(ml.zeros(1, ml.size(ml.ml_getfield(f, 'coeffs'), 2)))
        f = ml.ml_setfield(f, 'ishappy', 1)
    return f
