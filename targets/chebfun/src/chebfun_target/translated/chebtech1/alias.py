"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech1/alias.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def alias(coeffs: Any = _UNSET, m: Any = _UNSET) -> Any:
    if coeffs is not _UNSET:
        coeffs = ml.ml_copy(coeffs)
    e = ml.ml_empty()
    n = ml.size(coeffs, 1)
    if ml.ml_bool(ml.ml_gt(m, n)):
        coeffs = ml.ml_vertcat(coeffs, ml.zeros(ml.ml_sub(m, n), ml.size(coeffs, 2)))
        return coeffs
    if ml.ml_bool(ml.ml_eq(m, 1)):
        e = ml.ones(1, ml.ceil(ml.ml_mrdivide(n, 2)))
        e = ml.ml_set_cow(e, ml.ml_neg(1), ml.ml_colon(2, ml.ml_end(e, 0, 1), 2))
        coeffs = ml.ml_mtimes(e, ml.ml_get(coeffs, ml.ml_colon(1, ml.ml_end(coeffs, 0, 2), 2), ml.ML_COLON))
    elif ml.ml_bool(ml.ml_gt(m, ml.ml_mrdivide(n, 2))):
        j = ml.ml_transpose(ml.ml_colon(ml.ml_add(m, 1), n))
        k = ml.ml_add(ml.abs(ml.ml_add(ml.ml_sub(ml.mod(ml.ml_sub(ml.ml_add(j, m), 2), ml.ml_mtimes(2, m)), m), 1)), 1)
        p = ml.floor(ml.ml_mrdivide(ml.ml_add(ml.ml_sub(j, 1), m), ml.ml_mtimes(2, m)))
        t = ml.ml_power(ml.ml_neg(1), p)
        coeffs = ml.ml_set_cow(coeffs, ml.ml_add(ml.ml_get(coeffs, k, ml.ML_COLON), ml.bsxfun(ml.ml_times, t, ml.ml_get(coeffs, j, ml.ML_COLON))), k, ml.ML_COLON)
    else:
        for j in ml.ml_iter(ml.ml_colon(ml.ml_add(m, 1), n)):
            k = ml.ml_add(ml.abs(ml.ml_add(ml.ml_sub(ml.mod(ml.ml_sub(ml.ml_add(j, m), 2), ml.ml_mtimes(2, m)), m), 1)), 1)
            sgn = ml.ml_sub(1, ml.ml_mtimes(2, ml.mod(ml.floor(ml.ml_mrdivide(ml.ml_add(ml.ml_sub(j, 1), m), ml.ml_mtimes(2, m))), 2)))
            coeffs = ml.ml_set_cow(coeffs, ml.ml_add(ml.ml_get(coeffs, k, ml.ML_COLON), ml.ml_mtimes(sgn, ml.ml_get(coeffs, j, ml.ML_COLON))), k, ml.ML_COLON)
    coeffs = ml.ml_get(coeffs, ml.ml_colon(1, m), ml.ML_COLON)
    return coeffs
