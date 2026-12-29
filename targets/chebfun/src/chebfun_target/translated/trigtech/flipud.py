"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/flipud.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def flipud(f: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    f = ml.ml_setfield(f, 'values', ml.ml_vertcat(ml.ml_get(ml.ml_getfield(f, 'values', False), 1, ml.ML_COLON), ml.flipud(ml.ml_get(ml.ml_getfield(f, 'values', False), ml.ml_colon(2, ml.ml_end(ml.ml_getfield(f, 'values', False), 0, 2)), ml.ML_COLON))))
    if ml.ml_bool(ml.mod(ml.size(ml.ml_getfield(f, 'coeffs'), 1), 2)):
        f = ml.ml_setfield(f, 'coeffs', ml.flipud(ml.ml_getfield(f, 'coeffs')))
    else:
        _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(f, 'coeffs'), ml.conj(ml.ml_get(ml.ml_getfield(f, 'coeffs', False), 1)), 1)
        f = ml.ml_setfield(f, 'coeffs', _nested_tmp)
        _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(f, 'coeffs'), ml.flipud(ml.ml_get(ml.ml_getfield(f, 'coeffs', False), ml.ml_colon(2, ml.ml_end(ml.ml_getfield(f, 'coeffs', False), 0, 2)), ml.ML_COLON)), ml.ml_colon(2, ml.ml_end(ml.ml_getfield_or_empty(f, 'coeffs'), 0, 2)), ml.ML_COLON)
        f = ml.ml_setfield(f, 'coeffs', _nested_tmp)
    return f
