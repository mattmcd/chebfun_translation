"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/logical.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def logical(f: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    values = f.coeffs2vals(ml.ml_getfield(f, 'coeffs'))
    f = ml.ml_setfield(f, 'coeffs', ml.any(values, 1))
    return f
