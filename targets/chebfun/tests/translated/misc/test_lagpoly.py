"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/misc/test_lagpoly.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
lagpoly = LazySymbol('chebfun_target.translated.lagpoly', 'lagpoly')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_lagpoly(prefs: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (prefs,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        prefs = chebfunpref()
    tol = ml.ml_mtimes(1e5, ml.ml_getfield(ml.ml_getfield(prefs, 'techPrefs'), 'chebfuneps'))
    h0 = lagpoly(0)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h0, chebfun((lambda x: ml.ml_add(1, ml.ml_mtimes(0, x))), ml.ml_horzcat(0, ml.inf)))), tol), 1)
    h1 = lagpoly(1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h1, chebfun((lambda x: ml.ml_add(ml.ml_neg(x), 1)), ml.ml_horzcat(0, ml.inf)))), tol), 2)
    h2 = lagpoly(2)
    x = ml.linspace(0, 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(h2, x), ml.ml_mrdivide(ml.ml_add(ml.ml_sub(ml.ml_power(x, 2), ml.ml_mtimes(4, x)), 2), 2))), tol), 3)
    h3 = lagpoly(3)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(h3, x), ml.ml_mrdivide(ml.ml_add(ml.ml_sub(ml.ml_add(ml.ml_neg(ml.ml_power(x, 3)), ml.ml_mtimes(9, ml.ml_power(x, 2))), ml.ml_mtimes(18, x)), 6), 6))), tol), 4)
    h4 = lagpoly(4)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(h4, x), ml.ml_mrdivide(ml.ml_add(ml.ml_sub(ml.ml_add(ml.ml_sub(ml.ml_power(x, 4), ml.ml_mtimes(16, ml.ml_power(x, 3))), ml.ml_mtimes(72, ml.ml_power(x, 2))), ml.ml_mtimes(96, x)), 24), 24))), tol), 5)
    h5 = lagpoly(5)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(h5, x), ml.ml_mrdivide(ml.ml_add(ml.ml_sub(ml.ml_add(ml.ml_sub(ml.ml_add(ml.ml_neg(ml.ml_power(x, 5)), ml.ml_mtimes(25, ml.ml_power(x, 4))), ml.ml_mtimes(200, ml.ml_power(x, 3))), ml.ml_mtimes(600, ml.ml_power(x, 2))), ml.ml_mtimes(600, x)), 120), 120))), ml.ml_mtimes(10, tol)), 6)
    h6 = lagpoly(6)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(h6, x), ml.ml_mrdivide(ml.ml_add(ml.ml_sub(ml.ml_add(ml.ml_sub(ml.ml_add(ml.ml_sub(ml.ml_power(x, 6), ml.ml_mtimes(36, ml.ml_power(x, 5))), ml.ml_mtimes(450, ml.ml_power(x, 4))), ml.ml_mtimes(2400, ml.ml_power(x, 3))), ml.ml_mtimes(5400, ml.ml_power(x, 2))), ml.ml_mtimes(4320, x)), 720), 720))), ml.ml_mtimes(100, tol)), 7)
    a = 0.5
    h3a = lagpoly(3, a)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(h3a, x), ml.ml_add(ml.ml_sub(ml.ml_add(ml.ml_mrdivide(ml.ml_neg(ml.ml_power(x, 3)), 6), ml.ml_mrdivide(ml.ml_mtimes(ml.ml_add(a, 3), ml.ml_power(x, 2)), 2)), ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(ml.ml_add(a, 2), ml.ml_add(a, 3)), x), 2)), ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(ml.ml_add(a, 1), ml.ml_add(a, 2)), ml.ml_add(a, 3)), 6)))), tol), 8)
    binom = (lambda n, k: ml.ml_rdivide(ml.gamma(ml.ml_add(n, 1)), ml.ml_times(ml.gamma(ml.ml_add(ml.ml_sub(n, k), 1)), ml.gamma(ml.ml_add(k, 1)))))
    a = ml.ml_mrdivide(1, ml.sqrt(2))
    n = 7
    L = 0
    for i in ml.ml_iter(ml.ml_colon(0, n)):
        L = ml.ml_add(L, ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mpower(ml.ml_neg(1), i), ml.ml_get(binom, ml.ml_add(n, a), ml.ml_sub(n, i))), ml.ml_power(x, i)), ml.factorial(i)))
    h7a = lagpoly(n, a)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(h7a, x), L)), ml.ml_mtimes(10, tol)), 9)
    return pass_
