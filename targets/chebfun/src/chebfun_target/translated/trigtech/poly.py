"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/poly.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def poly(f: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        out = ml.ml_empty()
        return out
    out = ml.ml_transpose(ml.ml_getfield(f, 'coeffs'))
    return out
