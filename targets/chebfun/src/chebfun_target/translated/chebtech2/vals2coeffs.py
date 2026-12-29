"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech2/vals2coeffs.m via matlab-backends (NumPy)."""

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
    isEven = ml.ml_eq(ml.max(ml.abs(ml.ml_sub(values, ml.flipud(values))), ml.ml_empty(), 1), 0)
    isOdd = ml.ml_eq(ml.max(ml.abs(ml.ml_add(values, ml.flipud(values))), ml.ml_empty(), 1), 0)
    tmp = ml.ml_vertcat(ml.ml_get(values, ml.ml_colon(n, 2, ml.ml_neg(1)), ml.ML_COLON), ml.ml_get(values, ml.ml_colon(1, ml.ml_sub(n, 1)), ml.ML_COLON))
    if ml.ml_bool(ml.isreal(values)):
        coeffs = ml.ifft(tmp)
        coeffs = ml.real(coeffs)
    elif ml.ml_bool(ml.isreal(ml.ml_mtimes(1j, values))):
        coeffs = ml.ifft(ml.imag(tmp))
        coeffs = ml.ml_mtimes(1j, ml.real(coeffs))
    else:
        coeffs = ml.ifft(tmp)
    coeffs = ml.ml_get(coeffs, ml.ml_colon(1, n), ml.ML_COLON)
    coeffs = ml.ml_set_cow(coeffs, ml.ml_mtimes(2, ml.ml_get(coeffs, ml.ml_colon(2, ml.ml_sub(n, 1)), ml.ML_COLON)), ml.ml_colon(2, ml.ml_sub(n, 1)), ml.ML_COLON)
    coeffs = ml.ml_set_cow(coeffs, 0, ml.ml_colon(2, ml.ml_end(coeffs, 0, 2), 2), isEven)
    coeffs = ml.ml_set_cow(coeffs, 0, ml.ml_colon(1, ml.ml_end(coeffs, 0, 2), 2), isOdd)
    return coeffs
