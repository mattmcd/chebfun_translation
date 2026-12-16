"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/misc/test_ultrapts.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
ultrapts = LazySymbol('chebfun_target.translated.ultrapts', 'ultrapts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_ultrapts(pref: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    tol = 1e-14
    n = 42
    lambda_ = 0.3
    x = ultrapts(n, lambda_)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.size(x), ml.ml_horzcat(n, 1))), 1)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ultrapts, n, lambda_)
    x = _out_0
    w = _out_1
    v = _out_2
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.all(ml.ml_eq(ml.size(x), ml.ml_horzcat(n, 1)))) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(w), ml.ml_horzcat(1, n)))))) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(v), ml.ml_horzcat(n, 1))))), 2)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_mtimes(w, x)), tol)) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mtimes(w, ml.ml_power(x, 2)), 0.8843414686338345)), tol))), 3)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(x, 37), 9.131896381993957E-01)), tol), 4)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(w, 37), 4.332670514309510E-02)), tol), 5)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(v, 37), 3.115587460502451E-01)), tol), 6)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ultrapts, n, lambda_, ml.ml_horzcat(0, 10))
    x = _out_0
    w = _out_1
    v = _out_2
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mtimes(w, x), 30.1957169274024)), ml.ml_mtimes(31, tol))) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mtimes(w, ml.ml_power(x, 2)), 209.0472710358626)), ml.ml_mtimes(300, tol)))), 7)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(x, 38), 9.704505777068543E+00)), tol), 8)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(w, 38), 1.018229378664342E-01)), tol), 9)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_add(ml.ml_get(v, 38), 2.449177929215358E-01)), tol), 10)
    lambda_ = 0.8
    n = 251
    x = ultrapts(n, lambda_)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.size(x), ml.ml_horzcat(n, 1))), 11)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ultrapts, n, lambda_)
    x = _out_0
    w = _out_1
    v = _out_2
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.all(ml.ml_eq(ml.size(x), ml.ml_horzcat(n, 1)))) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(w), ml.ml_horzcat(1, n)))))) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(v), ml.ml_horzcat(n, 1))))), 12)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_mtimes(w, x)), tol)) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mtimes(w, ml.ml_power(x, 2)), 0.4744211549960596)), tol))), 13)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_add(ml.ml_get(x, 37), 8.958806879214126E-01)), tol), 14)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(w, 37), 3.406945649865882E-03)), tol), 15)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(v, 37), 2.321704534650446E-01)), tol), 16)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ultrapts, n, lambda_, ml.ml_horzcat(0, 10))
    x = _out_0
    w = _out_1
    v = _out_2
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mtimes(w, x), 112.1472319135050)), ml.ml_mtimes(100, tol))) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mtimes(w, ml.ml_power(x, 2)), 716.4962038918374)), ml.ml_mtimes(100, tol)))), 17)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(x, 38), 5.486606034997460E-01)), tol), 18)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(w, 38), 4.655102134393607E-02)), tol), 19)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_add(ml.ml_get(v, 38), 2.427562206703888E-01)), tol), 20)
    lambda_ = 7
    n = 551
    x = ultrapts(n, lambda_, 'asy')
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.size(x), ml.ml_horzcat(n, 1))), 21)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ultrapts, n, lambda_, 'asy')
    x = _out_0
    w = _out_1
    v = _out_2
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.all(ml.ml_eq(ml.size(x), ml.ml_horzcat(n, 1)))) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(w), ml.ml_horzcat(1, n)))))) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(v), ml.ml_horzcat(n, 1))))), 22)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_mtimes(w, x)), tol)) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mtimes(w, ml.ml_power(x, 2)), ml.ml_mtimes(ml.ml_mrdivide(429, 32768), ml.pi))), tol))), 23)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_add(ml.ml_get(x, 37), 9.748144265829347E-01)), tol), 24)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(w, 37), 4.244751593204416E-12)), tol), 25)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(v, 37), 6.123401324799126E-06)), tol), 26)
    lambda_ = 25.5
    n = 5e3
    x = ultrapts(n, lambda_, 'asy')
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.size(x), ml.ml_horzcat(n, 1))), 27)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ultrapts, n, lambda_, 'asy')
    x = _out_0
    w = _out_1
    v = _out_2
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.all(ml.ml_eq(ml.size(x), ml.ml_horzcat(n, 1)))) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(w), ml.ml_horzcat(1, n)))))) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(v), ml.ml_horzcat(n, 1))))), 28)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_mtimes(w, x)), tol)) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mtimes(w, ml.ml_power(x, 2)), ml.ml_mrdivide(281474976710656, 42710983650155457))), tol))), 29)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.sum(w), ml.ml_mrdivide(281474976710656, 805867616040669))), tol), 30)
    lambda_ = 0.6
    _out_0, _out_1 = ml.ml_call_nargout(2, ultrapts, 1, lambda_)
    x = _out_0
    w = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_eq(x, 0), 31)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(w, 1.887181162535959)), tol), 32)
    _out_0, _out_1 = ml.ml_call_nargout(2, ultrapts, 1, lambda_, ml.ml_horzcat(ml.ml_neg(10), 3))
    x = _out_0
    w = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_add(ml.ml_add(x, 10), ml.ml_sub(x, 3))), tol), 33)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_add(ml.ml_mtimes(w, x), 62.42774750787926)), ml.ml_mtimes(2, tol)), 34)
    _out_0, _out_1 = ml.ml_call_nargout(2, ultrapts, 2, lambda_)
    x = _out_0
    w = _out_1
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_lt(ml.abs(ml.ml_sub(x, ml.ml_vertcat(ml.ml_mrdivide(ml.ml_neg(ml.sqrt(5)), 4), ml.ml_mrdivide(ml.sqrt(5), 4)))), tol)), 35)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_lt(ml.abs(ml.ml_sub(w, ml.ml_horzcat(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(0.5, ml.gamma(ml.ml_add(lambda_, 0.5))), ml.sqrt(ml.pi)), ml.gamma(ml.ml_add(lambda_, 1))), ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(0.5, ml.gamma(ml.ml_add(lambda_, 0.5))), ml.sqrt(ml.pi)), ml.gamma(ml.ml_add(lambda_, 1)))))), tol)), 36)
    _out_0, _out_1 = ml.ml_call_nargout(2, ultrapts, 2, lambda_, ml.ml_horzcat(ml.ml_neg(10), 3))
    x = _out_0
    w = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.sum(w), 17.83649928796550)), tol), 37)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_add(ml.ml_mtimes(w, x), 62.42774750787926)), ml.ml_mtimes(10, tol)), 38)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mtimes(w, ml.ml_power(x, 2)), 453.9946459389969)), ml.ml_mtimes(100, tol)), 39)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_add(ml.ml_mtimes(w, ml.ml_power(x, 3)), 3237.463968416426)), ml.ml_mtimes(100, tol)), 40)
    return pass_
