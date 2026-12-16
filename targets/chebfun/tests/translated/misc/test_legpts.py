"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/misc/test_legpts.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
legpts = LazySymbol('chebfun_target.translated.legpts', 'legpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_legpts(pref: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    tol = 1e-14
    n = 42
    x = legpts(n)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.size(x), ml.ml_horzcat(n, 1))), 1)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, legpts, n)
    x = _out_0
    w = _out_1
    v = _out_2
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.all(ml.ml_eq(ml.size(x), ml.ml_horzcat(n, 1)))) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(w), ml.ml_horzcat(1, n)))))) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(v), ml.ml_horzcat(n, 1))))), 2)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_mtimes(w, x)), tol)) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mtimes(w, ml.ml_power(x, 2)), ml.ml_mrdivide(2, 3))), tol))), 3)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(x, 37), 0.910959724904127)), tol), 4)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(w, 37), 0.030479240699603)), tol), 5)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(v, 37), 0.265155501739424)), tol), 6)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, legpts, n, ml.ml_horzcat(0, 10))
    x = _out_0
    w = _out_1
    v = _out_2
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mtimes(w, x), 50)), ml.ml_mtimes(10, tol))) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mtimes(w, ml.ml_power(x, 2)), ml.ml_mrdivide(1000, 3))), ml.ml_mtimes(100, tol)))), 7)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(x, 38), 9.694617786774941)), tol), 8)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(w, 38), 0.127114797630565)), tol), 9)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_add(ml.ml_get(v, 38), 0.202027188941007)), tol), 10)
    n = 251
    x = legpts(n)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.size(x), ml.ml_horzcat(n, 1))), 11)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, legpts, n)
    x = _out_0
    w = _out_1
    v = _out_2
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.all(ml.ml_eq(ml.size(x), ml.ml_horzcat(n, 1)))) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(w), ml.ml_horzcat(1, n)))))) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(v), ml.ml_horzcat(n, 1))))), 12)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_mtimes(w, x)), tol)) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mtimes(w, ml.ml_power(x, 2)), ml.ml_mrdivide(2, 3))), tol))), 13)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_add(ml.ml_get(x, 37), 0.896467746955729)), tol), 14)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(w, 37), 0.005535005742012)), tol), 15)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(v, 37), 0.294960654628873)), tol), 16)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, legpts, n, ml.ml_horzcat(0, 10))
    x = _out_0
    w = _out_1
    v = _out_2
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mtimes(w, x), 50)), ml.ml_mtimes(10, tol))) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mtimes(w, ml.ml_power(x, 2)), ml.ml_mrdivide(1000, 3))), ml.ml_mtimes(100, tol)))), 17)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(x, 38), 0.545685271938239)), tol), 18)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(w, 38), 0.028372255931272)), tol), 19)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_add(ml.ml_get(v, 38), 0.306176997099458)), tol), 20)
    _out_0, _out_1 = ml.ml_call_nargout(2, legpts, 1)
    x = _out_0
    w = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_eq(x, 0), 21)
    pass_ = ml.ml_set(pass_, ml.ml_eq(w, 2), 22)
    _out_0, _out_1 = ml.ml_call_nargout(2, legpts, 1, ml.ml_horzcat(ml.ml_neg(10), 3))
    x = _out_0
    w = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_add(ml.ml_add(x, 10), ml.ml_sub(x, 3))), tol), 23)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_add(ml.ml_mtimes(w, x), 45.5)), tol), 24)
    _out_0, _out_1 = ml.ml_call_nargout(2, legpts, 2)
    x = _out_0
    w = _out_1
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_lt(ml.abs(ml.ml_sub(x, ml.ml_mrdivide(ml.ml_vertcat(ml.ml_neg(1), 1), ml.sqrt(3)))), tol)), 25)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_lt(ml.abs(ml.ml_sub(w, ml.ml_horzcat(1, 1))), tol)), 26)
    _out_0, _out_1 = ml.ml_call_nargout(2, legpts, 2, ml.ml_horzcat(ml.ml_neg(10), 3))
    x = _out_0
    w = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.sum(w), ml.diff(ml.ml_horzcat(ml.ml_neg(10), 3)))), tol), 27)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_add(ml.ml_mtimes(w, x), 45.5)), tol), 28)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mtimes(w, ml.ml_power(x, 2)), ml.ml_add(342, ml.ml_mrdivide(1, 3)))), ml.ml_mtimes(20, tol)), 29)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_add(ml.ml_mtimes(w, ml.ml_power(x, 3)), 2479.75)), ml.ml_mtimes(1000, tol)), 30)
    return pass_
