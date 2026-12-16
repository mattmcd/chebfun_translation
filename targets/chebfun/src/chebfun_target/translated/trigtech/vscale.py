"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/vscale.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def vscale(f: Any = _UNSET) -> Any:
    vscl = ml.ml_empty()
    c = ml.ml_getfield(f, 'coeffs')
    if ml.ml_bool(ml.isempty(c)):
        vscl = 0
    elif ml.ml_bool(ml.ml_eq(ml.size(c, 1), 1)):
        vscl = ml.abs(c)
    else:
        vals = f.coeffs2vals(c)
        vscl = ml.max(ml.abs(vals), ml.ml_empty(), 1)
    return vscl
