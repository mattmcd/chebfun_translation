"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/isequal.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def isequal(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        if ml.ml_bool(ml.isempty(g)):
            out = ml.true
        else:
            out = ml.false
        return out
    fcols = ml.ml_getfield(f, 'cols')
    frows = ml.ml_getfield(f, 'rows')
    fpiv = ml.ml_getfield(f, 'pivotValues')
    gcols = ml.ml_getfield(g, 'cols')
    grows = ml.ml_getfield(g, 'rows')
    gpiv = ml.ml_getfield(g, 'pivotValues')
    out = ml.ml_and(ml.ml_and(ml.isequal(fcols, gcols), ml.isequal(frows, grows)), ml.isequal(fpiv, gpiv))
    return out
