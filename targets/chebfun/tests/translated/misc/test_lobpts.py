"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/misc/test_lobpts.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
baryWeights = LazySymbol('chebfun_target.translated.baryWeights', 'baryWeights')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebpoly = LazySymbol('chebfun_target.translated.chebpoly', 'chebpoly')
lobpts = LazySymbol('chebfun_target.translated.lobpts', 'lobpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_lobpts(pref: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    err = ml.ml_empty()
    tol = 1e-14
    n = 42
    x = lobpts(n)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.size(x), ml.ml_horzcat(n, 1))), 1)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, lobpts, n)
    x = _out_0
    w = _out_1
    v = _out_2
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.all(ml.ml_eq(ml.size(x), ml.ml_horzcat(n, 1)))) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(w), ml.ml_horzcat(1, n)))))) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(v), ml.ml_horzcat(n, 1))))), 2)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_mtimes(w, x)), tol)) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mtimes(w, ml.ml_power(x, 2)), ml.ml_mrdivide(2, 3))), tol))), 3)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(x, 37), 0.922259214258616)), tol), 4)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(w, 37), 0.029306411216166)), tol), 5)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_add(ml.ml_get(v, 37), 0.622355798366776)), tol), 6)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.ml_get(x, 1), ml.ml_neg(1))) and ml.ml_bool(ml.ml_eq(ml.ml_get(x, n), 1))), 7)
    n = 8
    alp = 0.3
    bet = 1.2
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, lobpts, n, alp, bet)
    x = _out_0
    w = _out_1
    v = _out_2
    xc = chebfun('x')
    err = ml.zeros(ml.ml_sub(ml.ml_sub(ml.ml_mtimes(2, n), 1), 1), 1)
    for k in ml.ml_iter(ml.ml_colon(0, ml.ml_sub(ml.ml_sub(ml.ml_mtimes(2, n), 1), 2))):
        Tk = chebpoly(k)
        F = ml.ml_mtimes(ml.ml_mtimes(ml.ml_mpower(ml.ml_sub(1, xc), alp), ml.ml_mpower(ml.ml_add(1, xc), bet)), Tk)
        err = ml.ml_set(err, ml.ml_sub(ml.sum(F), ml.ml_mtimes(w, ml.ml_get(Tk, x))), ml.ml_add(k, 1))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err, ml.inf), tol), 8)
    v2 = baryWeights(x)
    pass_ = ml.ml_set(pass_, ml.ml_or(ml.ml_lt(ml.norm(ml.ml_sub(v, v2), ml.inf), tol), ml.ml_lt(ml.norm(ml.ml_add(v, v2), ml.inf), tol)), 9)
    return pass_
