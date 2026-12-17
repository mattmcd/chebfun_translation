"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_linearSystem2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')
ultraS = LazySymbol('chebfun_target.translated.ultraS._class', 'ultraS')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_linearSystem2(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    A = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = cheboppref()
    tol = 1e-10
    d = ml.ml_horzcat(ml.ml_neg(1), 1)
    A = chebop((lambda x, u: ml.ml_vertcat(ml.ml_add(ml.ml_add(ml.diff(ml.ml_cell_get(u, 1)), ml.ml_cell_get(u, 1)), ml.ml_mtimes(2, ml.ml_cell_get(u, 2))), ml.ml_add(ml.ml_sub(ml.diff(ml.ml_cell_get(u, 1)), ml.ml_cell_get(u, 1)), ml.diff(ml.ml_cell_get(u, 2))))), d)
    A = ml.ml_setfield(A, 'lbc', (lambda u: ml.ml_add(ml.ml_cell_get(u, 1), ml.diff(ml.ml_cell_get(u, 1)))))
    A = ml.ml_setfield(A, 'rbc', (lambda u: ml.diff(ml.ml_cell_get(u, 2))))
    x = chebfun('x', d)
    f = ml.ml_vertcat(ml.exp(x), chebfun(1, d))
    u = ml.ml_mldivide(A, f, pref)
    err1 = ml.norm(ml.ml_sub(ml.ml_get(A, u), f))
    bcFunLeft = ml.ml_get(ml.ml_getfield(A, 'lbc', False), u)
    bcFunRight = ml.ml_get(ml.ml_getfield(A, 'rbc', False), u)
    err2 = ml.ml_horzcat(ml.norm(ml.ml_get(bcFunLeft, ml.ml_get(d, 1))), ml.norm(ml.ml_get(bcFunRight, ml.ml_get(d, ml.ml_end(d, 0, 1)))))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err1), tol), 1)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_lt(err2, tol)), 2)
    A = ml.ml_setfield(A, 'domain', ml.ml_horzcat(ml.ml_neg(1), 0, 1))
    u = ml.ml_mldivide(A, f, pref)
    err3 = ml.norm(ml.ml_sub(ml.ml_get(A, u), f))
    bcFunLeft = ml.ml_get(ml.ml_getfield(A, 'lbc', False), u)
    bcFunRight = ml.ml_get(ml.ml_getfield(A, 'rbc', False), u)
    err4 = ml.ml_horzcat(ml.norm(ml.ml_get(bcFunLeft, ml.ml_get(d, 1))), ml.norm(ml.ml_get(bcFunRight, ml.ml_get(d, ml.ml_end(d, 0, 1)))))
    u1jump = ml.ml_dispatch('jump', ml.ml_cell_get(u, 1), 0)
    u2jump = ml.ml_dispatch('jump', ml.ml_cell_get(u, 2), 0)
    err5 = ml.ml_horzcat(ml.norm(u1jump), ml.norm(u2jump))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err3, tol), 3)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_lt(err4, tol)), 4)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_lt(err5, tol)), 5)
    pref = ml.ml_setfield(pref, 'discretization', ultraS)
    A = chebop(myop, d)
    A = ml.ml_setfield(A, 'lbc', (lambda u: ml.ml_add(ml.ml_cell_get(u, 1), ml.diff(ml.ml_cell_get(u, 1)))))
    A = ml.ml_setfield(A, 'rbc', (lambda u: ml.diff(ml.ml_cell_get(u, 2))))
    A = ml.ml_setfield(A, 'numVars', 2)
    u = ml.ml_mldivide(A, f, pref)
    err6 = ml.norm(ml.ml_sub(ml.ml_get(A, u), f))
    bcFunLeft = ml.ml_get(ml.ml_getfield(A, 'lbc', False), u)
    bcFunRight = ml.ml_get(ml.ml_getfield(A, 'rbc', False), u)
    err7 = ml.ml_horzcat(ml.norm(ml.ml_get(bcFunLeft, ml.ml_get(d, 1))), ml.norm(ml.ml_get(bcFunRight, ml.ml_get(d, ml.ml_end(d, 0, 1)))))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err6), tol), 6)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_lt(err7, tol)), 7)
    A = ml.ml_setfield(A, 'domain', ml.ml_horzcat(ml.ml_neg(1), 0, 1))
    u = ml.ml_mldivide(A, f, pref)
    err8 = ml.norm(ml.ml_sub(ml.ml_get(A, u), f))
    bcFunLeft = ml.ml_get(ml.ml_getfield(A, 'lbc', False), u)
    bcFunRight = ml.ml_get(ml.ml_getfield(A, 'rbc', False), u)
    err9 = ml.ml_horzcat(ml.norm(ml.ml_get(bcFunLeft, ml.ml_get(d, 1))), ml.norm(ml.ml_get(bcFunRight, ml.ml_get(d, ml.ml_end(d, 0, 1)))))
    u1jump = ml.ml_dispatch('jump', ml.ml_cell_get(u, 1), 0)
    u2jump = ml.ml_dispatch('jump', ml.ml_cell_get(u, 2), 0)
    err10 = ml.ml_horzcat(ml.norm(u1jump), ml.norm(u2jump))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err8, tol), 8)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_lt(err9, tol)), 9)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_lt(err10, tol)), 10)
    d = ml.ml_horzcat(ml.ml_neg(1), 1)
    A = chebop((lambda u: ml.ml_vertcat(ml.ml_add(ml.ml_add(ml.diff(ml.ml_cell_get(u, 1)), ml.ml_cell_get(u, 1)), ml.ml_mtimes(2, ml.ml_cell_get(u, 2))), ml.ml_add(ml.ml_sub(ml.diff(ml.ml_cell_get(u, 1)), ml.ml_cell_get(u, 1)), ml.diff(ml.ml_cell_get(u, 2))))), d)
    A = ml.ml_setfield(A, 'lbc', (lambda u: ml.ml_add(ml.ml_cell_get(u, 1), ml.diff(ml.ml_cell_get(u, 1)))))
    A = ml.ml_setfield(A, 'rbc', (lambda u: ml.diff(ml.ml_cell_get(u, 2))))
    pref = ml.ml_setfield(pref, 'discretization', ultraS)
    u = ml.ml_mldivide(A, f, pref)
    err11 = ml.norm(ml.ml_sub(ml.ml_get(A, u), f))
    bcFunLeft = ml.ml_get(ml.ml_getfield(A, 'lbc', False), u)
    bcFunRight = ml.ml_get(ml.ml_getfield(A, 'rbc', False), u)
    err12 = ml.ml_horzcat(ml.norm(ml.ml_get(bcFunLeft, ml.ml_get(d, 1))), ml.norm(ml.ml_get(bcFunRight, ml.ml_get(d, ml.ml_end(d, 0, 1)))))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(err11), tol), 11)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_lt(err12, tol)), 12)
    return pass_

def myop(x: Any = _UNSET, u: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    out = ml.ml_vertcat(ml.ml_add(ml.ml_add(ml.diff(ml.ml_cell_get(u, 1)), ml.ml_cell_get(u, 1)), ml.ml_mtimes(2, ml.ml_cell_get(u, 2))), ml.ml_add(ml.ml_sub(ml.diff(ml.ml_cell_get(u, 1)), ml.ml_cell_get(u, 1)), ml.diff(ml.ml_cell_get(u, 2))))
    return out
