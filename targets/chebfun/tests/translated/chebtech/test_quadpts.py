"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebtech/test_quadpts.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_quadpts(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        pref = chebtech.techPref()
    for m in ml.ml_iter(ml.ml_colon(1, 2)):
        if ml.ml_bool(ml.ml_eq(m, 1)):
            testTech = chebtech1()
        else:
            testTech = chebtech2()
        n = 10
        w = testTech.quadwts(n)
        x = testTech.chebpts(n)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.sum(w), 2)), ml.ml_mtimes(2, ml.eps)), m, 1)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_mtimes(w, x)), ml.eps), m, 2)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mtimes(w, ml.ml_power(x, 2)), ml.ml_mrdivide(2, 3))), ml.ml_mtimes(2, ml.eps)), m, 3)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_mtimes(w, ml.ml_power(x, 3))), ml.eps), m, 4)
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mtimes(w, ml.ml_power(x, 4)), ml.ml_mrdivide(2, 5))), ml.ml_mtimes(2, ml.eps)), m, 5)
        pass_ = ml.ml_set(pass_, ml.isempty(testTech.quadwts(0)), m, 6)
        pass_ = ml.ml_set(pass_, ml.ml_eq(testTech.quadwts(1), 2), m, 7)
        pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(testTech.quadwts(2), 1)), m, 8)
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.mod(n, 2)) or ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(w, ml.ml_colon(1, ml.ml_mrdivide(n, 2))), ml.ml_get(w, ml.ml_colon(n, ml.ml_add(ml.ml_mrdivide(n, 2), 1), ml.ml_neg(1)))), ml.inf), ml.ml_eps(n)))), m, 9)
    return pass_
