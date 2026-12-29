"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2v/isreal.m via matlab-backends (NumPy)."""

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
    for ii in ml.ml_iter(ml.ml_colon(1, ml.ml_getfield(f, 'nComponents'))):
        out = ml.ml_set_cow(out, ml.isreal(ml.ml_cell_get(ml.ml_getfield(f, 'components', False), ii)), ii)
    out = ml.all(out)
    return out
