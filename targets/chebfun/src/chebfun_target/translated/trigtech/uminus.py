"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/uminus.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def uminus(f: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    f = ml.ml_setfield(f, 'values', ml.ml_neg(ml.ml_getfield(f, 'values')))
    f = ml.ml_setfield(f, 'coeffs', ml.ml_neg(ml.ml_getfield(f, 'coeffs')))
    return f
