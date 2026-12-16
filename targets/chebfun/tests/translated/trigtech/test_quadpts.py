"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/trigtech/test_quadpts.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_quadpts(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        pref = trigtech.techPref()
    testTech = trigtech()
    n = 10
    w = testTech.quadwts(n)
    x = testTech.trigpts(n)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.sum(w), 2)), ml.ml_mtimes(2, ml.eps)), 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_mtimes(w, ml.sin(ml.ml_mtimes(ml.pi, x)))), ml.eps), 2)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_mtimes(w, ml.ml_times(ml.sin(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x)), ml.cos(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x))))), ml.ml_mtimes(2, ml.eps)), 3)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mtimes(w, ml.ml_power(ml.sin(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x)), 2)), 1)), ml.ml_mtimes(2, ml.eps)), 4)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mtimes(w, ml.ml_power(ml.cos(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x)), 2)), 1)), ml.ml_mtimes(2, ml.eps)), 5)
    pass_ = ml.ml_set(pass_, ml.isempty(testTech.quadwts(0)), 6)
    pass_ = ml.ml_set(pass_, ml.ml_eq(testTech.quadwts(1), 2), 7)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(testTech.quadwts(2), 1)), 8)
    return pass_
