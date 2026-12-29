"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/lval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def lval(f: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    c = ml.ml_empty()
    c = ml.ml_getfield(f, 'coeffs')
    c = ml.ml_set_cow(c, ml.ml_neg(ml.ml_get(c, ml.ml_colon(2, ml.ml_end(c, 0, 2), 2), ml.ML_COLON)), ml.ml_colon(2, ml.ml_end(c, 0, 2), 2), ml.ML_COLON)
    out = ml.sum(c, 1)
    return out
