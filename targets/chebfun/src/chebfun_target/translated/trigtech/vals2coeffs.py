"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/vals2coeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def vals2coeffs(values: Any = _UNSET) -> Any:
    coeffs = ml.ml_empty()
    n = ml.size(values, 1)
    if ml.ml_bool(ml.ml_le(n, 1)):
        coeffs = values
        return coeffs
    vals = ml.double(ml.ml_vertcat(values, ml.ml_get(values, 1, ml.ML_COLON)))
    isHerm = ml.ml_eq(ml.max(ml.abs(ml.ml_sub(vals, ml.conj(ml.ml_get(vals, ml.ml_colon(ml.ml_end(vals, 0, 2), 1, ml.ml_neg(1)), ml.ML_COLON)))), ml.ml_empty(), 1), 0)
    isSkew = ml.ml_eq(ml.max(ml.abs(ml.ml_add(vals, ml.conj(ml.ml_get(vals, ml.ml_colon(ml.ml_end(vals, 0, 2), 1, ml.ml_neg(1)), ml.ML_COLON)))), ml.ml_empty(), 1), 0)
    coeffs = ml.ml_mtimes(ml.ml_mrdivide(1, n), ml.fftshift(ml.fft(values, ml.ml_empty(), 1), 1))
    coeffs = ml.ml_set_cow(coeffs, ml.real(ml.ml_get(coeffs, ml.ML_COLON, isHerm)), ml.ML_COLON, isHerm)
    coeffs = ml.ml_set_cow(coeffs, ml.ml_mtimes(1j, ml.imag(ml.ml_get(coeffs, ml.ML_COLON, isSkew))), ml.ML_COLON, isSkew)
    if ml.ml_bool(ml.mod(n, 2)):
        even_odd_fix = ml.ml_power(ml.ml_neg(1), ml.ml_transpose(ml.ml_colon(ml.ml_mrdivide(ml.ml_neg(ml.ml_sub(n, 1)), 2), ml.ml_mrdivide(ml.ml_sub(n, 1), 2))))
    else:
        even_odd_fix = ml.ml_power(ml.ml_neg(1), ml.ml_transpose(ml.ml_colon(ml.ml_mrdivide(ml.ml_neg(n), 2), ml.ml_sub(ml.ml_mrdivide(n, 2), 1))))
    coeffs = ml.bsxfun(ml.ml_times, coeffs, even_odd_fix)
    return coeffs
