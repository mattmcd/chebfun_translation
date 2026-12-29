"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/flipud.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def flipud(f: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(f, 'coeffs'), ml.ml_neg(ml.ml_get(ml.ml_getfield(f, 'coeffs', False), ml.ml_colon(2, ml.ml_end(ml.ml_getfield(f, 'coeffs', False), 0, 2), 2), ml.ML_COLON)), ml.ml_colon(2, ml.ml_end(ml.ml_getfield_or_empty(f, 'coeffs'), 0, 2), 2), ml.ML_COLON)
    f = ml.ml_setfield(f, 'coeffs', _nested_tmp)
    return f
