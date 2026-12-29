"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/conj.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def conj(f: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    id = ml.ml_not(ml.ml_getfield(f, 'isReal'))
    if ml.ml_bool(ml.all(ml.ml_not(id))):
        return f
    _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(f, 'values'), ml.conj(ml.ml_get(ml.ml_getfield(f, 'values', False), ml.ML_COLON, id)), ml.ML_COLON, id)
    f = ml.ml_setfield(f, 'values', _nested_tmp)
    _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(f, 'coeffs'), ml.flipud(ml.conj(ml.ml_get(ml.ml_getfield(f, 'coeffs', False), ml.ML_COLON, id))), ml.ML_COLON, id)
    f = ml.ml_setfield(f, 'coeffs', _nested_tmp)
    return f
