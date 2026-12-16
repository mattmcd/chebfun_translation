"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/misc/test_hermpoly.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
hermpoly = LazySymbol('chebfun_target.translated.hermpoly', 'hermpoly')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_hermpoly(prefs: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (prefs,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        prefs = chebfunpref()
    tol = ml.ml_mtimes(1e6, ml.ml_getfield(ml.ml_getfield(prefs, 'techPrefs'), 'chebfuneps'))
    h0 = hermpoly(0)
    err = ml.norm(ml.ml_sub(h0, chebfun((lambda x: ml.ml_add(1, ml.ml_mtimes(0, x))), ml.ml_horzcat(ml.ml_neg(ml.inf), ml.inf))))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 1)
    h1 = hermpoly(1)
    err = ml.norm(ml.ml_sub(h1, chebfun((lambda x: ml.ml_mtimes(2, x)), ml.ml_horzcat(ml.ml_neg(ml.inf), ml.inf))))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 2)
    h2 = hermpoly(2)
    err = ml.norm(ml.ml_sub(h2, chebfun((lambda x: ml.ml_sub(ml.ml_mtimes(4, ml.ml_power(x, 2)), 2)), ml.ml_horzcat(ml.ml_neg(ml.inf), ml.inf))))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 3)
    h3 = hermpoly(3)
    x = ml.linspace(ml.ml_neg(1), 1)
    err = ml.norm(ml.ml_add(ml.ml_sub(ml.feval(h3, x), ml.ml_mtimes(8, ml.ml_power(x, 3))), ml.ml_mtimes(12, x)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 4)
    h4 = hermpoly(4)
    x = ml.linspace(ml.ml_neg(1), 1)
    err = ml.norm(ml.ml_sub(ml.feval(h4, x), ml.ml_add(ml.ml_sub(ml.ml_mtimes(16, ml.ml_power(x, 4)), ml.ml_mtimes(48, ml.ml_power(x, 2))), 12)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 5)
    h5 = hermpoly(5)
    x = ml.linspace(ml.ml_neg(1), 1)
    err = ml.norm(ml.ml_sub(ml.feval(h5, x), ml.ml_add(ml.ml_sub(ml.ml_mtimes(32, ml.ml_power(x, 5)), ml.ml_mtimes(160, ml.ml_power(x, 3))), ml.ml_mtimes(120, x))))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, ml.ml_mtimes(10, tol)), 6)
    h6 = hermpoly(6)
    x = ml.linspace(ml.ml_neg(1), 1)
    err = ml.norm(ml.ml_sub(ml.feval(h6, x), ml.ml_sub(ml.ml_add(ml.ml_sub(ml.ml_mtimes(64, ml.ml_power(x, 6)), ml.ml_mtimes(480, ml.ml_power(x, 4))), ml.ml_mtimes(720, ml.ml_power(x, 2))), 120)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, ml.ml_mtimes(100, tol)), 7)
    h0 = hermpoly(0, 'prob')
    err = ml.norm(ml.ml_sub(h0, chebfun((lambda x: ml.ml_add(1, ml.ml_mtimes(0, x))), ml.ml_horzcat(ml.ml_neg(ml.inf), ml.inf))))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 8)
    h1 = hermpoly(1, 'prob')
    err = ml.norm(ml.ml_sub(h1, chebfun((lambda x: x), ml.ml_horzcat(ml.ml_neg(ml.inf), ml.inf))))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 9)
    h2 = hermpoly(2, 'prob')
    g2 = chebfun((lambda x: ml.ml_sub(ml.ml_power(x, 2), 1)), ml.ml_horzcat(ml.ml_neg(ml.inf), ml.inf))
    err = ml.norm(ml.ml_sub(h2, chebfun((lambda x: ml.ml_sub(ml.ml_power(x, 2), 1)), ml.ml_horzcat(ml.ml_neg(ml.inf), ml.inf))))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 10)
    h3 = hermpoly(3, 'prob')
    x = ml.linspace(ml.ml_neg(1), 1)
    err = ml.norm(ml.ml_sub(ml.feval(h3, x), ml.ml_sub(ml.ml_power(x, 3), ml.ml_mtimes(3, x))))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 11)
    h4 = hermpoly(4, 'prob')
    x = ml.linspace(ml.ml_neg(1), 1)
    err = ml.norm(ml.ml_sub(ml.feval(h4, x), ml.ml_add(ml.ml_sub(ml.ml_power(x, 4), ml.ml_mtimes(6, ml.ml_power(x, 2))), 3)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 12)
    h5 = hermpoly(5, 'prob')
    x = ml.linspace(ml.ml_neg(1), 1)
    err = ml.norm(ml.ml_sub(ml.feval(h5, x), ml.ml_add(ml.ml_sub(ml.ml_power(x, 5), ml.ml_mtimes(10, ml.ml_power(x, 3))), ml.ml_mtimes(15, x))))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 13)
    h6 = hermpoly(6, 'prob')
    x = ml.linspace(ml.ml_neg(1), 1)
    ml.norm(ml.ml_sub(ml.feval(h6, x), ml.ml_sub(ml.ml_add(ml.ml_sub(ml.ml_power(x, 6), ml.ml_mtimes(15, ml.ml_power(x, 4))), ml.ml_mtimes(45, ml.ml_power(x, 2))), 15)))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, ml.ml_mtimes(10, tol)), 14)
    return pass_
