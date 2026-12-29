"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2v/feval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def feval(F: Any = _UNSET, x: Any = _UNSET, y: Any = _UNSET) -> Any:
    vals = ml.ml_empty()
    if ml.ml_bool(ml.isempty(F)):
        vals = ml.ml_empty()
        return vals
    nF = ml.ml_getfield(F, 'nComponents')
    vals = ml.zeros(nF, ml.length(x))
    for jj in ml.ml_iter(ml.ml_colon(1, nF)):
        vals = ml.ml_set_cow(vals, ml.feval(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), jj), x, y), jj, ml.ML_COLON)
    return vals
