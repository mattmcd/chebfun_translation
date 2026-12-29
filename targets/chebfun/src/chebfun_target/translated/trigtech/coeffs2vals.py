"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/coeffs2vals.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def coeffs2vals(coeffs: Any = _UNSET) -> Any:
    values = ml.ml_empty()
    n = ml.size(coeffs, 1)
    if ml.ml_bool(ml.ml_le(n, 1)):
        values = coeffs
        return values
    if ml.ml_bool(ml.mod(n, 2)):
        even_odd_fix = ml.ml_power(ml.ml_neg(1), ml.ml_transpose(ml.ml_colon(ml.ml_mrdivide(ml.ml_neg(ml.ml_sub(n, 1)), 2), ml.ml_mrdivide(ml.ml_sub(n, 1), 2))))
    else:
        even_odd_fix = ml.ml_power(ml.ml_neg(1), ml.ml_transpose(ml.ml_colon(ml.ml_mrdivide(ml.ml_neg(n), 2), ml.ml_sub(ml.ml_mrdivide(n, 2), 1))))
    coeffs = ml.bsxfun(ml.ml_times, coeffs, even_odd_fix)
    isHerm = ml.ml_eq(ml.max(ml.abs(ml.imag(coeffs)), ml.ml_empty(), 1), 0)
    isSkew = ml.ml_eq(ml.max(ml.abs(ml.real(coeffs)), ml.ml_empty(), 1), 0)
    values = ml.ifft(ml.ifftshift(ml.ml_mtimes(n, coeffs), 1), ml.ml_empty(), 1)
    vals = ml.ml_vertcat(values, ml.ml_get(values, 1, ml.ML_COLON))
    hermvals = ml.ml_mrdivide(ml.ml_add(vals, ml.flipud(ml.conj(vals))), 2)
    skewvals = ml.ml_mrdivide(ml.ml_sub(vals, ml.flipud(ml.conj(vals))), 2)
    values = ml.ml_set_cow(values, ml.ml_get(hermvals, ml.ml_colon(1, ml.ml_sub(ml.ml_end(hermvals, 0, 2), 1)), isHerm), ml.ML_COLON, isHerm)
    values = ml.ml_set_cow(values, ml.ml_get(skewvals, ml.ml_colon(1, ml.ml_sub(ml.ml_end(skewvals, 0, 2), 1)), isSkew), ml.ML_COLON, isSkew)
    return values
