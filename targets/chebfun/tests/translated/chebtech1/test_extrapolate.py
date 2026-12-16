"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebtech1/test_extrapolate.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_extrapolate(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebtech.techPref()
    tol = ml.ml_mtimes(100, ml.ml_getfield(pref, 'chebfuneps'))
    s = 0
    n = 17
    x = chebtech1.chebpts(n)
    f = chebtech1()
    for k in ml.ml_iter(ml.ml_colon(1, 2)):
        values = ml.ml_rdivide(ml.sin(ml.ml_sub(x, ml.ml_get(x, 4))), ml.ml_sub(x, ml.ml_get(x, 4)))
        newValues = f.extrapolate(values)
        pass_ = ml.ml_set(pass_, ml.all(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(newValues, 4, ml.ML_COLON), 1)), tol)), ml.ml_add(1, s))
        values = ml.ml_rdivide(ml.sin(ml.ml_sub(ml.ml_sub(x, ml.ml_get(x, 4)), ml.eps)), ml.ml_sub(x, ml.ml_get(x, 4)))
        newValues = f.extrapolate(values)
        pass_ = ml.ml_set(pass_, ml.all(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(newValues, 4, ml.ML_COLON), 1)), tol)), ml.ml_add(2, s))
        x = ml.repmat(x, 1, 2)
        s = ml.ml_mrdivide(ml.length(pass_), 2)
    return pass_
