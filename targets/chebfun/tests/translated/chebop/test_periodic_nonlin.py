"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_periodic_nonlin.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebcolloc2 = LazySymbol('chebfun_target.translated.chebcolloc2._class', 'chebcolloc2')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')
trigspec = LazySymbol('chebfun_target.translated.trigspec._class', 'trigspec')
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_periodic_nonlin(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    N = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = cheboppref()
    tol = 1e-8
    dom = ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi)
    f = chebfun((lambda x: ml.cos(ml.ml_mtimes(2, x))), dom)
    u0 = f
    N = chebop((lambda u: ml.ml_sub(ml.diff(u, 2), ml.sin(u))), dom)
    N = ml.ml_setfield(N, 'bc', 'periodic')
    N = ml.ml_setfield(N, 'init', u0)
    pref = ml.ml_setfield(pref, 'discretization', chebcolloc2)
    u = ml.ml_dispatch('solvebvp', N, f, pref)
    N = ml.ml_setfield(N, 'bc', (lambda dom=dom: (lambda x, u: ml.ml_vertcat(ml.ml_sub(ml.ml_get(u, ml.ml_get(dom, 2)), ml.ml_get(u, ml.ml_get(dom, 1))), ml.ml_sub(ml.feval(ml.diff(u), ml.ml_get(dom, 2)), ml.feval(ml.diff(u), ml.ml_get(dom, 1))))))())
    N = ml.ml_setfield(N, 'init', u0)
    v = ml.ml_mldivide(N, f)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, v), ml.inf), tol), 1)
    dom = ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi)
    f = chebfun((lambda x: ml.cos(x)), dom)
    u0 = f
    N = chebop((lambda u: ml.ml_sub(ml.diff(u), ml.ml_times(u, ml.cos(u)))), dom)
    N = ml.ml_setfield(N, 'bc', 'periodic')
    N = ml.ml_setfield(N, 'init', u0)
    u = ml.ml_mldivide(N, f)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_mtimes(N, u), f)), tol), 2)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(u, ml.ml_get(dom, 1)), ml.ml_get(u, ml.ml_get(dom, 2)))), tol), 3)
    pass_ = ml.ml_set(pass_, ml.isequal(ml.get(ml.ml_cell_get(ml.ml_getfield(u, 'funs', False), 1), 'tech'), trigtech), 4)
    dom = ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi)
    f = chebfun((lambda x: ml.cos(x)), dom)
    u0 = f
    N = chebop((lambda u: ml.ml_sub(ml.diff(u, 2), ml.ml_times(ml.ml_power(u, 2), ml.cos(u)))), dom)
    N = ml.ml_setfield(N, 'bc', 'periodic')
    N = ml.ml_setfield(N, 'init', u0)
    u = ml.ml_mldivide(N, f)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_mtimes(N, u), f)), tol), 5)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(u, ml.ml_get(dom, 1)), ml.ml_get(u, ml.ml_get(dom, 2)))), tol), 6)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.feval(ml.diff(u), ml.ml_get(dom, 1)), ml.feval(ml.diff(u), ml.ml_get(dom, 2)))), tol), 7)
    pass_ = ml.ml_set(pass_, ml.isequal(ml.get(ml.ml_cell_get(ml.ml_getfield(u, 'funs', False), 1), 'tech'), trigtech), 8)
    dom = ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi)
    f = chebfun((lambda x: ml.cos(x)), dom)
    u0 = f
    N = chebop((lambda u: ml.ml_sub(ml.diff(u, 2), ml.ml_times(ml.ml_power(u, 2), ml.cos(u)))), dom)
    N = ml.ml_setfield(N, 'bc', 'periodic')
    N = ml.ml_setfield(N, 'init', u0)
    pref = ml.ml_setfield(pref, 'discretization', trigspec)
    u = ml.ml_dispatch('solvebvp', N, f, pref)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_mtimes(N, u), f)), ml.ml_mtimes(1e3, tol)), 9)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(u, ml.ml_get(dom, 1)), ml.ml_get(u, ml.ml_get(dom, 2)))), tol), 10)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.feval(ml.diff(u), ml.ml_get(dom, 1)), ml.feval(ml.diff(u), ml.ml_get(dom, 2)))), tol), 11)
    pass_ = ml.ml_set(pass_, ml.isequal(ml.get(ml.ml_cell_get(ml.ml_getfield(u, 'funs', False), 1), 'tech'), trigtech), 12)
    pass_ = ml.ml_set(pass_, ml.isreal(u), 13)
    return pass_
