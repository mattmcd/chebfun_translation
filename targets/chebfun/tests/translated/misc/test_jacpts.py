"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/misc/test_jacpts.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
jacpts = LazySymbol('chebfun_target.translated.jacpts', 'jacpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_jacpts(pref: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    tol = 1e-12
    n = 42
    a = ml.ml_neg(0.1)
    b = 0.3
    x = jacpts(n, a, b)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.size(x), ml.ml_horzcat(n, 1))), 1)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, jacpts, n, a, b)
    x = _out_0
    w = _out_1
    v = _out_2
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.all(ml.ml_eq(ml.size(x), ml.ml_horzcat(n, 1)))) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(w), ml.ml_horzcat(1, n)))))) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(v), ml.ml_horzcat(n, 1))))), 2)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mtimes(w, x), 0.363593965943934)), tol)) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mtimes(w, ml.ml_power(x, 2)), 0.670376374709129)), tol))), 3)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(x, 37), 0.912883347814032)), tol), 4)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(w, 37), 0.046661910947553)), tol), 5)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(v, 37), 0.320696510075909)), tol), 6)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, jacpts, n, a, b, ml.ml_horzcat(0, 10))
    x = _out_0
    w = _out_1
    v = _out_2
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mtimes(w, x), 81.519974175437831)), ml.ml_mtimes(10, tol))) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mtimes(w, ml.ml_power(x, 2)), 585.9248143859594)), ml.ml_mtimes(100, tol)))), 7)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(x, 38), 9.702339316456870)), tol), 8)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(w, 38), 0.279566831611687)), tol), 9)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_add(ml.ml_get(v, 38), 0.248832970298009)), tol), 10)
    a = ml.ml_neg(0.7)
    b = 1.3
    n = 251
    x = jacpts(n, a, b)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.size(x), ml.ml_horzcat(n, 1))), 11)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, jacpts, n, a, b)
    x = _out_0
    w = _out_1
    v = _out_2
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.all(ml.ml_eq(ml.size(x), ml.ml_horzcat(n, 1)))) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(w), ml.ml_horzcat(1, n)))))) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(v), ml.ml_horzcat(n, 1))))), 12)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mtimes(w, x), 5.693053859952719)), ml.ml_mtimes(2, tol))) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mtimes(w, ml.ml_power(x, 2)), 5.218632704956658)), ml.ml_mtimes(2, tol)))), 13)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_add(ml.ml_get(x, 37), 0.893103435898983)), tol), 14)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(w, 37), 1.962534523788093e-04)), tol), 15)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(v, 37), 0.042040484981163)), tol), 16)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, jacpts, n, a, b, ml.ml_horzcat(0, 10))
    x = _out_0
    w = _out_1
    v = _out_2
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mtimes(w, x), 859.7954446702054)), ml.ml_mtimes(200, tol))) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mtimes(w, ml.ml_power(x, 2)), 7881.458242810217)), ml.ml_mtimes(2000, tol)))), 17)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(x, 38), 0.562894092705871)), tol), 18)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(w, 38), 0.002830847963541)), tol), 19)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_add(ml.ml_get(v, 38), 0.045147639085330)), tol), 20)
    a = 1
    b = 2
    _out_0, _out_1 = ml.ml_call_nargout(2, jacpts, 1, a, b)
    x = _out_0
    w = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(x, ml.ml_mrdivide(ml.ml_sub(b, a), ml.ml_add(ml.ml_add(a, b), 2)))), tol), 21)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(w, ml.ml_mtimes(ml.ml_mpower(2, ml.ml_add(ml.ml_add(a, b), 1)), ml.beta(ml.ml_add(a, 1), ml.ml_add(b, 1))))), tol), 22)
    _out_0, _out_1 = ml.ml_call_nargout(2, jacpts, 2e5, 0.2, 0.2)
    x1 = _out_0
    w1 = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.sum(ml.ml_mtimes(w1, x1))), ml.ml_mtimes(10, ml.eps)), 23)
    pass_ = ml.ml_set(pass_, ml.true, 24)
    _out_0, _out_1 = ml.ml_call_nargout(2, jacpts, 114, ml.ml_neg(0.5), 0)
    w = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_sub(ml.sum(w), ml.ml_mtimes(2, ml.sqrt(2))), ml.ml_mtimes(10, ml.eps)), 25)
    _out_0, _out_1 = ml.ml_call_nargout(2, jacpts, 1e5, 1, 1)
    x = _out_0
    w = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_sub(ml.sum(w), ml.ml_mrdivide(4, 3)), ml.ml_mtimes(100, ml.eps)), 26)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_sub(ml.ml_mtimes(w, ml.ml_power(x, 2)), ml.ml_mrdivide(4, 15)), ml.ml_mtimes(10, ml.eps)), 27)
    _out_0, _out_1 = ml.ml_call_nargout(2, jacpts, 25, 0.3, 0.5, 'GW')
    x = _out_0
    w = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.sum(w), 1.652030414885670)), ml.ml_mtimes(100, ml.eps)), 28)
    a = 0.1785
    b = 2
    _out_0, _out_1 = ml.ml_call_nargout(2, jacpts, 100, a, b, ml.ml_horzcat(ml.ml_neg(1), 1), 'asy')
    x1a = _out_0
    w1a = _out_1
    _out_0, _out_1 = ml.ml_call_nargout(2, jacpts, 100, a, b, ml.ml_horzcat(ml.ml_neg(1), 1), 'rec')
    x1r = _out_0
    w1r = _out_1
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(x1a, x1r)), ml.ml_mtimes(100, ml.eps))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(w1a, w1r)), ml.ml_mtimes(100, ml.eps)))), 29)
    a = 0.14
    b = 1.1
    interval = ml.ml_horzcat(ml.ml_neg(2), 3)
    w_true = 14.285331512144
    _out_0, _out_1 = ml.ml_call_nargout(2, jacpts, 1, a, b, interval)
    x = _out_0
    w = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(w, w_true)), 1e-12), 30)
    a = 2
    b = 2
    interval = ml.ml_horzcat(ml.ml_neg(2), 3)
    w_true = ml.ml_mrdivide(625, 6)
    _out_0, _out_1 = ml.ml_call_nargout(2, jacpts, 1, a, b, interval)
    x = _out_0
    w = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(w, w_true)), 1e-13), 31)
    return pass_
