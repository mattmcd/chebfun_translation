"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech1/coeffs2vals.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def coeffs2vals(coeffs: Any = _UNSET) -> Any:
    values = ml.ml_empty()
    w = ml.ml_empty()
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, coeffs)
    n = _out_0
    m = _out_1
    if ml.ml_bool(ml.ml_le(n, 1)):
        values = coeffs
        return values
    isEven = ml.ml_eq(ml.max(ml.abs(ml.ml_get(coeffs, ml.ml_colon(2, ml.ml_end(coeffs, 0, 2), 2), ml.ML_COLON)), ml.ml_empty(), 1), 0)
    isOdd = ml.ml_eq(ml.max(ml.abs(ml.ml_get(coeffs, ml.ml_colon(1, ml.ml_end(coeffs, 0, 2), 2), ml.ML_COLON)), ml.ml_empty(), 1), 0)
    w = _PERSIST.get('coeffs2vals:w', ml.ml_empty())
    if ml.ml_bool(ml.ml_ne(ml.size(w, 1), ml.ml_mtimes(2, n))):
        w = ml.ml_transpose(ml.ml_mrdivide(ml.exp(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(1j), ml.ml_colon(0, ml.ml_sub(ml.ml_mtimes(2, n), 1))), ml.pi), ml.ml_mtimes(2, n))), 2))
        _PERSIST['coeffs2vals:w'] = w
        w = ml.ml_set_cow(w, ml.ml_vertcat(ml.ml_mtimes(2, ml.ml_get(w, 1)), 0), ml.ml_horzcat(1, ml.ml_add(n, 1)))
        _PERSIST['coeffs2vals:w'] = w
        w = ml.ml_set_cow(w, ml.ml_neg(ml.ml_get(w, ml.ml_colon(ml.ml_add(n, 2), ml.ml_end(w, 0, 1)))), ml.ml_colon(ml.ml_add(n, 2), ml.ml_end(w, 0, 1)))
        _PERSIST['coeffs2vals:w'] = w
    c_mirror = ml.ml_vertcat(coeffs, ml.ones(1, m), ml.ml_get(coeffs, ml.ml_colon(ml.ml_end(coeffs, 0, 2), 2, ml.ml_neg(1)), ml.ML_COLON))
    c_weight = ml.bsxfun(ml.ml_times, c_mirror, w)
    values = ml.fft(c_weight)
    values = ml.ml_get(values, ml.ml_colon(n, 1, ml.ml_neg(1)), ml.ML_COLON)
    if ml.ml_bool(ml.isreal(coeffs)):
        values = ml.real(values)
    elif ml.ml_bool(ml.isreal(ml.ml_mtimes(1j, coeffs))):
        values = ml.ml_mtimes(1j, ml.imag(values))
    values = ml.ml_set_cow(values, ml.ml_mrdivide(ml.ml_add(ml.ml_get(values, ml.ML_COLON, isEven), ml.flipud(ml.ml_get(values, ml.ML_COLON, isEven))), 2), ml.ML_COLON, isEven)
    values = ml.ml_set_cow(values, ml.ml_mrdivide(ml.ml_sub(ml.ml_get(values, ml.ML_COLON, isOdd), ml.flipud(ml.ml_get(values, ml.ML_COLON, isOdd))), 2), ml.ML_COLON, isOdd)
    return values
