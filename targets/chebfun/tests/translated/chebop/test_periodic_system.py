"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_periodic_system.m via matlab-backends (NumPy)."""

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

def test_periodic_system(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    L = ml.ml_empty()
    N = ml.ml_empty()
    classCheck = ml.ml_empty()
    err = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = cheboppref()
    tol = 2e-10
    dom = ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi)
    f = ml.ml_vertcat(chebfun(0, dom), chebfun((lambda x: ml.cos(x)), dom))
    u0 = f
    N = chebop((lambda x, u, v: ml.ml_vertcat(ml.ml_add(ml.ml_sub(u, ml.diff(v)), v), ml.ml_sub(ml.diff(u, 2), ml.cos(v)))), dom)
    N = ml.ml_setfield(N, 'bc', 'periodic')
    N = ml.ml_setfield(N, 'init', u0)
    pref = ml.ml_setfield(pref, 'discretization', chebcolloc2)
    u = ml.ml_dispatch('solvebvp', N, f, pref)
    N = ml.ml_setfield(N, 'bc', (lambda dom=dom: (lambda x, u, v: ml.ml_vertcat(ml.ml_sub(ml.ml_get(u, ml.ml_get(dom, 1)), ml.ml_get(u, ml.ml_get(dom, 2))), ml.ml_sub(ml.feval(ml.diff(u), ml.ml_get(dom, 1)), ml.feval(ml.diff(u), ml.ml_get(dom, 2))), ml.ml_sub(ml.ml_get(v, ml.ml_get(dom, 1)), ml.ml_get(v, ml.ml_get(dom, 2))))))())
    N = ml.ml_setfield(N, 'init', u0)
    v = ml.ml_mldivide(N, f)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(u, v), ml.inf), 1)
    dom = ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi)
    L = chebop((lambda x, u, v: ml.ml_vertcat(ml.ml_sub(u, ml.diff(v)), ml.ml_add(ml.diff(u, 2), v))), dom)
    L = ml.ml_setfield(L, 'bc', 'periodic')
    F = ml.ml_vertcat(chebfun(0, dom), chebfun((lambda x: ml.cos(x)), dom))
    U = ml.ml_mldivide(L, F)
    u = ml.ml_cell_get(U, 1)
    v = ml.ml_cell_get(U, 2)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(u, ml.diff(v))), 2)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_add(ml.diff(u, 2), v), ml.ml_cell_get(F, 2))), 3)
    err = ml.ml_set(err, ml.abs(ml.ml_sub(ml.ml_get(u, ml.ml_get(dom, 1)), ml.ml_get(u, ml.ml_get(dom, 2)))), 4)
    err = ml.ml_set(err, ml.abs(ml.ml_sub(ml.feval(ml.diff(u), ml.ml_get(dom, 1)), ml.feval(ml.diff(u), ml.ml_get(dom, 2)))), 5)
    err = ml.ml_set(err, ml.abs(ml.ml_sub(ml.ml_get(v, ml.ml_get(dom, 1)), ml.ml_get(v, ml.ml_get(dom, 2)))), 6)
    err = ml.ml_set(err, ml.abs(ml.ml_sub(ml.feval(ml.diff(v), ml.ml_get(dom, 1)), ml.feval(ml.diff(v), ml.ml_get(dom, 2)))), 7)
    classCheck = ml.ml_set(classCheck, (ml.ml_bool(ml.isequal(ml.get(ml.ml_cell_get(ml.ml_getfield(u, 'funs', False), 1), 'tech'), trigtech)) and ml.ml_bool(ml.isequal(ml.get(ml.ml_cell_get(ml.ml_getfield(v, 'funs', False), 1), 'tech'), trigtech))), 1)
    dom = ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi)
    N = chebop((lambda x, u, v: ml.ml_vertcat(ml.ml_add(ml.ml_sub(u, ml.diff(v)), v), ml.ml_sub(ml.diff(u, 2), ml.cos(v)))), dom)
    N = ml.ml_setfield(N, 'bc', 'periodic')
    F = ml.ml_vertcat(chebfun(0, dom), chebfun((lambda x: ml.cos(x)), dom))
    N = ml.ml_setfield(N, 'init', F)
    U = ml.ml_mldivide(N, F)
    u = ml.ml_cell_get(U, 1)
    v = ml.ml_cell_get(U, 2)
    err = ml.ml_set(err, ml.norm(ml.ml_add(ml.ml_sub(u, ml.diff(v)), v)), 8)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_sub(ml.diff(u, 2), ml.cos(v)), ml.ml_cell_get(F, 2))), 9)
    err = ml.ml_set(err, ml.abs(ml.ml_sub(ml.ml_get(u, ml.ml_get(dom, 1)), ml.ml_get(u, ml.ml_get(dom, 2)))), 10)
    err = ml.ml_set(err, ml.abs(ml.ml_sub(ml.feval(ml.diff(u), ml.ml_get(dom, 1)), ml.feval(ml.diff(u), ml.ml_get(dom, 2)))), 11)
    err = ml.ml_set(err, ml.abs(ml.ml_sub(ml.ml_get(v, ml.ml_get(dom, 1)), ml.ml_get(v, ml.ml_get(dom, 2)))), 12)
    err = ml.ml_set(err, ml.abs(ml.ml_sub(ml.feval(ml.diff(v), ml.ml_get(dom, 1)), ml.feval(ml.diff(v), ml.ml_get(dom, 2)))), 13)
    classCheck = ml.ml_set(classCheck, (ml.ml_bool(ml.isequal(ml.get(ml.ml_cell_get(ml.ml_getfield(u, 'funs', False), 1), 'tech'), trigtech)) and ml.ml_bool(ml.isequal(ml.get(ml.ml_cell_get(ml.ml_getfield(v, 'funs', False), 1), 'tech'), trigtech))), 2)
    dom = ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi)
    L = chebop((lambda x, u, v: ml.ml_vertcat(ml.ml_sub(u, ml.diff(v)), ml.ml_add(ml.diff(u, 2), v))), dom)
    L = ml.ml_setfield(L, 'bc', 'periodic')
    F = ml.ml_vertcat(chebfun(0, dom), chebfun((lambda x: ml.cos(x)), dom))
    pref = ml.ml_setfield(pref, 'discretization', trigspec)
    U = ml.ml_dispatch('solvebvp', L, F, pref)
    u = ml.ml_cell_get(U, 1)
    v = ml.ml_cell_get(U, 2)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(u, ml.diff(v))), 14)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_add(ml.diff(u, 2), v), ml.ml_cell_get(F, 2))), 15)
    err = ml.ml_set(err, ml.abs(ml.ml_sub(ml.ml_get(u, ml.ml_get(dom, 1)), ml.ml_get(u, ml.ml_get(dom, 2)))), 16)
    err = ml.ml_set(err, ml.abs(ml.ml_sub(ml.feval(ml.diff(u), ml.ml_get(dom, 1)), ml.feval(ml.diff(u), ml.ml_get(dom, 2)))), 17)
    err = ml.ml_set(err, ml.abs(ml.ml_sub(ml.ml_get(v, ml.ml_get(dom, 1)), ml.ml_get(v, ml.ml_get(dom, 2)))), 18)
    err = ml.ml_set(err, ml.abs(ml.ml_sub(ml.feval(ml.diff(v), ml.ml_get(dom, 1)), ml.feval(ml.diff(v), ml.ml_get(dom, 2)))), 19)
    classCheck = ml.ml_set(classCheck, (ml.ml_bool(ml.isequal(ml.get(ml.ml_cell_get(ml.ml_getfield(u, 'funs', False), 1), 'tech'), trigtech)) and ml.ml_bool(ml.isequal(ml.get(ml.ml_cell_get(ml.ml_getfield(v, 'funs', False), 1), 'tech'), trigtech))), 3)
    pass_ = ml.ml_horzcat(classCheck, ml.ml_lt(err, tol))
    return pass_
