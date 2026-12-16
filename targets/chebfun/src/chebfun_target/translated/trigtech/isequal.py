"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/isequal.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def isequal(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    out = (ml.ml_bool((ml.ml_bool(ml.all(ml.ml_eq(ml.size(ml.ml_getfield(f, 'coeffs')), ml.size(ml.ml_getfield(g, 'coeffs'))))) and ml.ml_bool(ml.all(ml.ml_eq(ml.ml_get(f.values, ml.ML_COLON), ml.ml_get(g.values, ml.ML_COLON)))))) and ml.ml_bool(ml.all(ml.ml_eq(ml.ml_get(f.coeffs, ml.ML_COLON), ml.ml_get(g.coeffs, ml.ML_COLON)))))
    return out
