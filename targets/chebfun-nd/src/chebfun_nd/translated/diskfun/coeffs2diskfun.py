"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfun/coeffs2diskfun.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def coeffs2diskfun(X: Any = _UNSET) -> Any:
    F = ml.ml_empty()
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, X)
    m = _out_0
    n = _out_1
    if ml.ml_bool(ml.ml_eq(ml.mod(n, 2), 1)):
        X = ml.ml_horzcat(ml.zeros(m, 1), X)
    if ml.ml_bool(ml.ml_eq(ml.mod(m, 2), 0)):
        m = ml.ml_add(m, 1)
        X = chebtech2.alias(X, m)
    vals = ml.ml_transpose(trigtech.coeffs2vals(ml.ml_transpose(chebtech2.coeffs2vals(X))))
    vals = ml.real(vals)
    vals = ml.ml_get(vals, ml.ml_colon(ml.ml_add(ml.floor(ml.ml_mrdivide(m, 2)), 1), m), ml.ML_COLON)
    F = diskfun(vals)
    return F
