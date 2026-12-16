"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/getvscl.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def getvscl(f: Any = _UNSET) -> Any:
    vscale = ml.ml_empty()
    if ml.ml_bool(ml.isempty(ml.ml_getfield(f, 'coeffs'))):
        vscale = 0
    else:
        values = f.coeffs2vals(ml.ml_getfield(f, 'coeffs'))
        vscale = ml.max(ml.abs(values), ml.ml_empty(), 1)
    return vscale
