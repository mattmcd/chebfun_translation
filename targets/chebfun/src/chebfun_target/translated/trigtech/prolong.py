"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/prolong.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def prolong(f: Any = _UNSET, nOut: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    coeffs = ml.ml_empty()
    n = ml.length(f)
    if ml.ml_bool(ml.ml_eq(nOut, n)):
        return f
    coeffs = ml.ml_getfield(f, 'coeffs')
    if ml.ml_bool(ml.ml_eq(ml.mod(n, 2), 0)):
        coeffs = ml.ml_vertcat(ml.ml_mtimes(0.5, ml.ml_get(coeffs, 1, ml.ML_COLON)), ml.ml_get(coeffs, ml.ml_colon(2, ml.ml_end(coeffs, 0, 2)), ml.ML_COLON), ml.ml_mtimes(0.5, ml.ml_get(coeffs, 1, ml.ML_COLON)))
        n = ml.ml_add(n, 1)
    if ml.ml_bool(ml.ml_eq(nOut, n)):
        f = ml.ml_setfield(f, 'coeffs', coeffs)
        f = ml.ml_setfield(f, 'values', f.coeffs2vals(ml.ml_getfield(f, 'coeffs')))
        _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(f, 'values'), ml.real(ml.ml_get(ml.ml_getfield(f, 'values', False), ml.ML_COLON, ml.ml_getfield(f, 'isReal'))), ml.ML_COLON, ml.ml_getfield(f, 'isReal'))
        f = ml.ml_setfield(f, 'values', _nested_tmp)
        return f
    if ml.ml_bool(ml.ml_gt(nOut, n)):
        kup = ml.ceil(ml.ml_mrdivide(ml.ml_sub(nOut, n), 2))
        kdown = ml.floor(ml.ml_mrdivide(ml.ml_sub(nOut, n), 2))
        coeffs = ml.ml_vertcat(ml.zeros(kup, ml.size(coeffs, 2)), coeffs, ml.zeros(kdown, ml.size(coeffs, 2)))
        f = ml.ml_setfield(f, 'coeffs', coeffs)
        f = ml.ml_setfield(f, 'values', f.coeffs2vals(ml.ml_getfield(f, 'coeffs')))
        _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(f, 'values'), ml.real(ml.ml_get(ml.ml_getfield(f, 'values', False), ml.ML_COLON, ml.ml_getfield(f, 'isReal'))), ml.ML_COLON, ml.ml_getfield(f, 'isReal'))
        f = ml.ml_setfield(f, 'values', _nested_tmp)
        return f
    if ml.ml_bool(ml.ml_lt(nOut, n)):
        kup = ml.floor(ml.ml_mrdivide(ml.ml_sub(n, nOut), 2))
        kdown = ml.ceil(ml.ml_mrdivide(ml.ml_sub(n, nOut), 2))
        coeffs = ml.ml_set_cow(coeffs, ml.ml_empty(), ml.ml_colon(ml.ml_add(ml.ml_sub(ml.ml_end(coeffs, 0, 2), kdown), 1), ml.ml_end(coeffs, 0, 2)), ml.ML_COLON)
        coeffs = ml.ml_set_cow(coeffs, ml.ml_empty(), ml.ml_colon(1, kup), ml.ML_COLON)
        if ml.ml_bool(ml.ml_lt(kup, kdown)):
            coeffs = ml.ml_set_cow(coeffs, ml.ml_mtimes(2, ml.ml_get(coeffs, 1, ml.ML_COLON)), 1, ml.ML_COLON)
        f = ml.ml_setfield(f, 'coeffs', coeffs)
        f = ml.ml_setfield(f, 'values', f.coeffs2vals(ml.ml_getfield(f, 'coeffs')))
        _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(f, 'values'), ml.real(ml.ml_get(ml.ml_getfield(f, 'values', False), ml.ML_COLON, ml.ml_getfield(f, 'isReal'))), ml.ML_COLON, ml.ml_getfield(f, 'isReal'))
        f = ml.ml_setfield(f, 'values', _nested_tmp)
        return f
    return f
