"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfun/vals2coeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def vals2coeffs(X: Any = _UNSET) -> Any:
    if X is not _UNSET:
        X = ml.ml_copy(X)
    if ml.ml_bool(ml.isempty(X)):
        return X
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.size, X)
    m = _out_0
    n = _out_1
    p = _out_2
    if ml.ml_bool(ml.ml_gt(m, 1)):
        X = ml.ifft(ml.ml_vertcat(ml.ml_get(X, ml.ml_colon(m, 2, ml.ml_neg(1)), ml.ML_COLON, ml.ML_COLON), X), ml.ml_mtimes(2, ml.ml_sub(m, 1)), 1)
        X = ml.ml_mtimes(2, ml.ml_get(X, ml.ml_colon(1, m), ml.ML_COLON, ml.ML_COLON))
        X = ml.ml_set_cow(X, ml.ml_mrdivide(ml.ml_get(X, 1, ml.ML_COLON, ml.ML_COLON), 2), 1, ml.ML_COLON, ml.ML_COLON)
        X = ml.ml_set_cow(X, ml.ml_mrdivide(ml.ml_get(X, m, ml.ML_COLON, ml.ML_COLON), 2), m, ml.ML_COLON, ml.ML_COLON)
    X = ml.fftshift(ml.fftshift(ml.fft(ml.fft(X, ml.ml_empty(), 2), ml.ml_empty(), 3), 2), 3)
    scl_p = ml.ml_mtimes(ml.ml_mrdivide(ml.ml_mrdivide(1, n), p), even_odd_fix(p))
    scl_n = even_odd_fix(n)
    Enp = ml.reshape(ml.ml_mtimes(ml.ml_transpose(scl_n), scl_p), ml.ml_horzcat(1, n, p))
    X = ml.ml_times(X, ml.repmat(Enp, m, 1, 1))
    return X

def even_odd_fix(n: Any = _UNSET) -> Any:
    scl = ml.ml_empty()
    if ml.ml_bool(ml.mod(n, 2)):
        scl = ml.ml_power(ml.ml_neg(1), ml.ml_colon(ml.ml_mrdivide(ml.ml_neg(ml.ml_sub(n, 1)), 2), ml.ml_mrdivide(ml.ml_sub(n, 1), 2)))
    else:
        scl = ml.ml_power(ml.ml_neg(1), ml.ml_colon(ml.ml_mrdivide(ml.ml_neg(n), 2), ml.ml_sub(ml.ml_mrdivide(n, 2), 1)))
    return scl
