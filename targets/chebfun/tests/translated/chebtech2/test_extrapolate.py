"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebtech2/test_extrapolate.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_extrapolate(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    values = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebtech.techPref()
    tol = ml.ml_mtimes(100, ml.ml_getfield(pref, 'chebfuneps'))
    s = 0
    n = 17
    x = chebtech2.chebpts(n)
    f = chebtech2()
    for k in ml.ml_iter(ml.ml_colon(1, 2)):
        values = ml.ml_rdivide(ml.sin(x), x)
        newValues = f.extrapolate(values)
        pass_ = ml.ml_set(pass_, ml.all(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(newValues, ml.ml_mrdivide(ml.ml_add(n, 1), 2), ml.ML_COLON), 1)), tol)), ml.ml_add(1, s))
        values = ml.ml_rdivide(ml.sin(ml.ml_sub(x, ml.eps)), x)
        newValues = f.extrapolate(values)
        pass_ = ml.ml_set(pass_, ml.all(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(newValues, ml.ml_mrdivide(ml.ml_add(n, 1), 2), ml.ML_COLON), 1)), tol)), ml.ml_add(2, s))
        values = ml.sign(ml.ml_add(x, 1))
        values = ml.ml_set(values, ml.NaN, 1, ml.ML_COLON)
        newValues = f.extrapolate(values)
        pass_ = ml.ml_set(pass_, ml.all(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(newValues, 1, ml.ML_COLON), 1)), tol)), ml.ml_add(3, s))
        values = ml.sign(ml.ml_sub(x, 1))
        values = ml.ml_set(values, ml.NaN, ml.ml_end(values, 0, 2), ml.ML_COLON)
        newValues = f.extrapolate(values)
        pass_ = ml.ml_set(pass_, ml.all(ml.ml_lt(ml.abs(ml.ml_add(ml.ml_get(newValues, ml.ml_end(newValues, 0, 2), ml.ML_COLON), 1)), tol)), ml.ml_add(4, s))
        values = ml.sin(x)
        newValues = f.extrapolate(values)
        pass_ = ml.ml_set(pass_, ml.ml_not(ml.any(ml.ml_sub(ml.ml_get(values, ml.ML_COLON), ml.ml_get(newValues, ml.ML_COLON)))), ml.ml_add(5, s))
        values = ml.ml_rdivide(ml.sin(x), x)
        newValues = f.extrapolate(values)
        pass_ = ml.ml_set(pass_, ml.ml_not(ml.any(ml.ml_sub(ml.ml_get(values, ml.ML_COLON), ml.ml_get(newValues, ml.ML_COLON)))), ml.ml_add(6, s))
        x = ml.repmat(x, 1, 2)
        s = ml.ml_mrdivide(ml.length(pass_), 2)
    return pass_
