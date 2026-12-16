"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_polyfitL1.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebpoly = LazySymbol('chebfun_target.translated.chebpoly', 'chebpoly')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_polyfitL1(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = 1e-8
    f = chebfun((lambda x: ml.ml_mtimes(ml.exp(x), ml.sin(ml.ml_mtimes(10, x)))))
    n = 5
    p1best = ml.ml_dispatch('polyfitL1', f, n)
    T = chebpoly(ml.ml_colon(0, n))
    err = ml.ml_sub(f, p1best)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.sum(ml.ml_times(T, ml.sign(err)))), tol), 1)
    n = 10
    p1best = ml.ml_dispatch('polyfitL1', f, n)
    err = ml.ml_sub(f, p1best)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.sum(ml.ml_times(T, ml.sign(err)))), tol), 2)
    f = chebfun((lambda x: ml.ml_mtimes(ml.exp(x), ml.sin(ml.ml_mtimes(10, x)))), ml.ml_horzcat(ml.ml_neg(2), 2))
    n = 5
    p1best = ml.ml_dispatch('polyfitL1', f, n)
    err = ml.ml_sub(f, p1best)
    T = chebpoly(ml.ml_colon(0, n), ml.ml_horzcat(ml.ml_neg(2), 2))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.sum(ml.ml_times(T, ml.sign(err)))), tol), 3)
    f = chebfun((lambda x: ml.abs(x)), 'splitting', 'on')
    n = 7
    p = ml.ml_dispatch('polyfitL1', f, n)
    err = ml.ml_sub(f, p)
    T = chebpoly(ml.ml_colon(0, n))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.sum(ml.ml_times(T, ml.sign(err)))), tol), 4)
    dom = ml.ml_horzcat(ml.ml_neg(2), 2)
    f = chebfun((lambda x: ml.abs(x)), dom, 'splitting', 'on')
    n = 7
    p = ml.ml_dispatch('polyfitL1', f, n)
    err = ml.ml_sub(f, p)
    T = chebpoly(ml.ml_colon(0, n), dom)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.sum(ml.ml_times(T, ml.sign(err)))), tol), 5)
    f = chebfun((lambda x: ml.ml_times(ml.sin(ml.ml_sub(x, 0.1)), ml.cos(ml.ml_mtimes(3, x)))), ml.ml_horzcat(ml.ml_neg(3), 2))
    n = 11
    T = chebpoly(ml.ml_colon(0, n), ml.ml_horzcat(ml.ml_neg(3), 2))
    p1best = ml.ml_dispatch('polyfitL1', f, n)
    err = ml.ml_sub(f, p1best)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.sum(ml.ml_times(T, ml.sign(err)))), tol), 6)
    dom = ml.ml_horzcat(0, 100)
    f = chebfun((lambda x: ml.ml_add(ml.sin(ml.ml_sub(x, 0.1)), ml.cos(ml.ml_mtimes(3, x)))), dom)
    n = 11
    T = chebpoly(ml.ml_colon(0, n), dom)
    p1best = ml.ml_dispatch('polyfitL1', f, n)
    err = ml.ml_sub(f, p1best)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.sum(ml.ml_times(T, ml.sign(err)))), tol), 7)
    dom = ml.ml_horzcat(0, 100)
    f = chebfun((lambda x: ml.ml_add(ml.sin(ml.ml_sub(x, 0.1)), ml.cos(ml.ml_mtimes(3, x)))), dom)
    n = 101
    T = chebpoly(ml.ml_colon(0, n), dom)
    p1best = ml.ml_dispatch('polyfitL1', f, n)
    err = ml.ml_sub(f, p1best)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.sum(ml.ml_times(T, ml.sign(err)))), tol), 8)
    return pass_
