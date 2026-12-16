"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/fliplr.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def fliplr(f: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    f = ml.ml_setfield(f, 'values', ml.fliplr(ml.ml_getfield(f, 'values')))
    f = ml.ml_setfield(f, 'coeffs', ml.fliplr(ml.ml_getfield(f, 'coeffs')))
    return f
