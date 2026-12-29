"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech2/coeffs2vals.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def coeffs2vals(coeffs: Any = _UNSET) -> Any:
    if coeffs is not _UNSET:
        coeffs = ml.ml_copy(coeffs)
    values = ml.ml_empty()
    n = ml.size(coeffs, 1)
    if ml.ml_bool(ml.ml_le(n, 1)):
        values = coeffs
        return values
    isEven = ml.ml_eq(ml.max(ml.abs(ml.ml_get(coeffs, ml.ml_colon(2, ml.ml_end(coeffs, 0, 2), 2), ml.ML_COLON)), ml.ml_empty(), 1), 0)
    isOdd = ml.ml_eq(ml.max(ml.abs(ml.ml_get(coeffs, ml.ml_colon(1, ml.ml_end(coeffs, 0, 2), 2), ml.ML_COLON)), ml.ml_empty(), 1), 0)
    coeffs = ml.ml_set_cow(coeffs, ml.ml_mrdivide(ml.ml_get(coeffs, ml.ml_colon(2, ml.ml_sub(n, 1)), ml.ML_COLON), 2), ml.ml_colon(2, ml.ml_sub(n, 1)), ml.ML_COLON)
    tmp = ml.ml_vertcat(coeffs, ml.ml_get(coeffs, ml.ml_colon(ml.ml_sub(n, 1), 2, ml.ml_neg(1)), ml.ML_COLON))
    if ml.ml_bool(ml.isreal(coeffs)):
        values = ml.real(ml.fft(tmp))
    elif ml.ml_bool(ml.isreal(ml.ml_mtimes(1j, coeffs))):
        values = ml.ml_mtimes(1j, ml.real(ml.fft(ml.imag(tmp))))
    else:
        values = ml.fft(tmp)
    values = ml.ml_get(values, ml.ml_colon(n, 1, ml.ml_neg(1)), ml.ML_COLON)
    values = ml.ml_set_cow(values, ml.ml_mrdivide(ml.ml_add(ml.ml_get(values, ml.ML_COLON, isEven), ml.flipud(ml.ml_get(values, ml.ML_COLON, isEven))), 2), ml.ML_COLON, isEven)
    values = ml.ml_set_cow(values, ml.ml_mrdivide(ml.ml_sub(ml.ml_get(values, ml.ML_COLON, isOdd), ml.flipud(ml.ml_get(values, ml.ML_COLON, isOdd))), 2), ml.ML_COLON, isOdd)
    return values
