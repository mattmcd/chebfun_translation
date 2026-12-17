"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@deltafun/sum.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def sum(f: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    out = ml.sum(ml.ml_getfield(f, 'funPart'))
    if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(f, 'deltaMag')))):
        out = ml.ml_add(out, ml.sum(ml.ml_get(ml.ml_getfield(f, 'deltaMag', False), 1, ml.ML_COLON)))
    return out
