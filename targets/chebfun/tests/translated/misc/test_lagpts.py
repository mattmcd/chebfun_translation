"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/misc/test_lagpts.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
lagpts = LazySymbol('chebfun_target.translated.lagpts', 'lagpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_lagpts(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e3, ml.ml_getfield(pref, 'chebfuneps'))
    n = 42
    x = lagpts(n)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.size(x), ml.ml_horzcat(n, 1))), 1)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, lagpts, n)
    x = _out_0
    w = _out_1
    v = _out_2
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.all(ml.ml_eq(ml.size(x), ml.ml_horzcat(n, 1)))) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(w), ml.ml_horzcat(1, n)))))) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(v), ml.ml_horzcat(n, 1))))), 2)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_le(ml.abs(ml.ml_sub(ml.ml_mtimes(w, x), 1)), tol)) and ml.ml_bool(ml.ml_le(ml.abs(ml.ml_sub(ml.ml_mtimes(w, ml.ml_power(x, 2)), 2)), tol))), 3)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(x, 37), 98.388267163326702)), tol), 4)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(w, 7), 0.055372813167092)), tol), 5)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(v, 17), 0.002937421407003)), tol), 6)
    n = 251
    x = lagpts(n)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.size(x), ml.ml_horzcat(n, 1))), 7)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, lagpts, n)
    x = _out_0
    w = _out_1
    v = _out_2
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.all(ml.ml_eq(ml.size(x), ml.ml_horzcat(n, 1)))) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(w), ml.ml_horzcat(1, n)))))) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(v), ml.ml_horzcat(n, 1))))), 8)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mtimes(w, x), 1)), ml.ml_mtimes(100, tol))) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mtimes(w, ml.ml_power(x, 2)), 2)), ml.ml_mtimes(100, tol)))), 9)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(x, 37), 13.309000189442097)), tol), 10)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(w, 3), 0.050091759039996)), tol), 11)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(v, 3), 0.214530194346947)), ml.ml_mtimes(10, tol)), 12)
    n = 42
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, lagpts, n, ml.ml_horzcat(1, ml.inf))
    x = _out_0
    w = _out_1
    v = _out_2
    e = ml.exp(1)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mtimes(w, x), ml.ml_mrdivide(2, e))), tol)) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mtimes(w, ml.ml_power(x, 2)), ml.ml_mrdivide(5, e))), tol))), 13)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, lagpts, n, ml.ml_horzcat(ml.ml_neg(ml.inf), ml.ml_neg(1)))
    x = _out_0
    w = _out_1
    v = _out_2
    e = ml.exp(1)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_add(ml.ml_mtimes(w, x), ml.ml_mrdivide(2, e))), tol)) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mtimes(w, ml.ml_power(x, 2)), ml.ml_mrdivide(5, e))), tol))), 14)
    return pass_
