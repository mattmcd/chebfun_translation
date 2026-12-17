"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_linearInit.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebcolloc2 = LazySymbol('chebfun_target.translated.chebcolloc2._class', 'chebcolloc2')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')
ultraS = LazySymbol('chebfun_target.translated.ultraS._class', 'ultraS')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_linearInit(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    if pref is not _UNSET:
        pref = ml.ml_copy(pref)
    pass_ = ml.ml_empty()
    A = ml.ml_empty()
    N = ml.ml_empty()
    err = ml.ml_empty()
    dom = ml.ml_horzcat(0, ml.pi)
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = cheboppref()
    N = chebop((lambda x, u: ml.ml_add(ml.diff(u, 2), ml.ml_times(x, u))), dom)
    N = ml.ml_setfield(N, 'lbc', 2)
    N = ml.ml_setfield(N, 'rbc', 3)
    x = chebfun((lambda x: x), dom)
    rhs = ml.sin(x)
    pref = ml.ml_setfield(pref, 'discretization', chebcolloc2)
    N = ml.ml_setfield(N, 'init', ml.sin(ml.ml_mtimes(20, x)))
    u1 = ml.ml_dispatch('solvebvp', N, rhs, pref)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_get(N, u1), rhs)), 1)
    err = ml.ml_set(err, ml.ml_add(ml.abs(ml.feval(ml.ml_get(ml.ml_getfield(N, 'lbc', False), u1), ml.ml_get(dom, 1))), ml.abs(ml.feval(ml.ml_get(ml.ml_getfield(N, 'rbc', False), u1), ml.ml_get(dom, ml.ml_end(dom, 0, 1))))), 2)
    pref = ml.ml_setfield(pref, 'discretization', ultraS)
    N = ml.ml_setfield(N, 'domain', ml.ml_horzcat(0, 1, ml.pi))
    u2 = ml.ml_dispatch('solvebvp', N, rhs, pref)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_get(N, u2), rhs)), 3)
    err = ml.ml_set(err, ml.ml_add(ml.abs(ml.feval(ml.ml_get(ml.ml_getfield(N, 'lbc', False), u1), ml.ml_get(dom, 1))), ml.abs(ml.feval(ml.ml_get(ml.ml_getfield(N, 'rbc', False), u1), ml.ml_get(dom, ml.ml_end(dom, 0, 1))))), 4)
    d = ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi)
    A = chebop((lambda x, u, v: ml.ml_vertcat(ml.ml_sub(u, ml.diff(v)), ml.ml_add(ml.diff(u), v))), d)
    A = ml.ml_setfield(A, 'lbc', (lambda u, v: ml.ml_add(u, 1)))
    A = ml.ml_setfield(A, 'rbc', (lambda u, v: v))
    x = chebfun('x', d)
    N = ml.ml_setfield(N, 'init', ml.ml_vertcat(ml.cos(ml.ml_mtimes(20, x)), ml.sin(ml.ml_mtimes(20, x))))
    rhs = ml.ml_vertcat(ml.exp(ml.ml_neg(ml.ml_power(x, 2))), ml.ml_add(1, ml.exp(ml.ml_neg(ml.ml_power(x, 2)))))
    uv = ml.ml_mldivide(A, rhs, pref)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_get(A, uv), rhs)), 5)
    err = ml.ml_set(err, ml.ml_add(ml.abs(ml.feval(ml.ml_get(ml.ml_getfield(A, 'lbc', False), ml.ml_cell_get(uv, 1), ml.ml_cell_get(uv, 2)), ml.ml_get(d, 1))), ml.abs(ml.feval(ml.ml_get(ml.ml_getfield(A, 'rbc', False), ml.ml_cell_get(uv, 1), ml.ml_cell_get(uv, 2)), ml.ml_get(d, ml.ml_end(d, 0, 1))))), 6)
    tol = ml.ml_mtimes(1e3, ml.ml_getfield(pref, 'bvpTol'))
    pass_ = ml.ml_lt(err, tol)
    return pass_
