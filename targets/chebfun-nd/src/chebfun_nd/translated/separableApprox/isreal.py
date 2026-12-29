"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/isreal.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def isreal(f: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        out = ml.true
        return out
    cols = ml.ml_getfield(f, 'cols')
    rows = ml.ml_getfield(f, 'rows')
    piv = ml.ml_getfield(f, 'pivotValues')
    out = (ml.ml_bool((ml.ml_bool(ml.isreal(piv)) and ml.ml_bool(ml.isreal(cols)))) and ml.ml_bool(ml.isreal(rows)))
    return out
