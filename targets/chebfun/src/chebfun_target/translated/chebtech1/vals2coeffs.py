"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech1/vals2coeffs.m via matlab-backends (NumPy)."""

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
    w = _PERSIST.get('vals2coeffs:w', ml.ml_empty())
    if ml.ml_bool(ml.ml_ne(ml.size(w, 1), n)):
        w = ml.ml_mtimes(2, ml.ml_transpose(ml.exp(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(1j, ml.ml_colon(0, ml.ml_sub(n, 1))), ml.pi), ml.ml_mtimes(2, n)))))
        _PERSIST['vals2coeffs:w'] = w
    tmp = ml.ml_vertcat(ml.ml_get(values, ml.ml_colon(n, 1, ml.ml_neg(1)), ml.ML_COLON), values)
    coeffs = ml.ifft(tmp)
    coeffs = ml.bsxfun(ml.ml_times, w, ml.ml_get(coeffs, ml.ml_colon(1, n), ml.ML_COLON))
    coeffs = ml.ml_set_cow(coeffs, ml.ml_mrdivide(ml.ml_get(coeffs, 1, ml.ML_COLON), 2), 1, ml.ML_COLON)
    if ml.ml_bool(ml.isreal(values)):
        coeffs = ml.real(coeffs)
    elif ml.ml_bool(ml.isreal(ml.ml_mtimes(1j, values))):
        coeffs = ml.ml_mtimes(1j, ml.imag(coeffs))
    coeffs = ml.ml_set_cow(coeffs, 0, ml.ml_colon(2, ml.ml_end(coeffs, 0, 2), 2), isEven)
    coeffs = ml.ml_set_cow(coeffs, 0, ml.ml_colon(1, ml.ml_end(coeffs, 0, 2), 2), isOdd)
    return coeffs
