"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefun/coeffs2spherefun.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def coeffs2spherefun(X: Any = _UNSET) -> Any:
    F = ml.ml_empty()
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, X)
    m = _out_0
    n = _out_1
    if ml.ml_bool(ml.ml_eq(ml.mod(n, 2), 1)):
        X = ml.ml_horzcat(ml.zeros(m, 1), X)
        n = ml.ml_add(n, 1)
    if ml.ml_bool(ml.ml_eq(ml.mod(m, 2), 1)):
        X = ml.ml_vertcat(ml.zeros(1, n), X)
        m = ml.ml_add(m, 1)
    VALS = ml.ml_transpose(trigtech.coeffs2vals(ml.ml_transpose(trigtech.coeffs2vals(X))))
    VALS = ml.ml_get(VALS, ml.ml_horzcat(ml.ml_colon(ml.ml_add(ml.floor(ml.ml_mrdivide(m, 2)), 1), m), 1), ml.ML_COLON)
    VALS = ml.real(VALS)
    F = spherefun(VALS)
    return F
