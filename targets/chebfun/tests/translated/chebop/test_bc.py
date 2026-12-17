"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop/test_bc.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_bc(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    A = ml.ml_empty()
    N = ml.ml_empty()
    err = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = cheboppref()
    d = ml.ml_horzcat(ml.ml_neg(3), 4)
    A = chebop((lambda x, u: ml.ml_add(ml.ml_add(ml.diff(u, 2), ml.ml_mtimes(4, ml.diff(u))), u)), d)
    A = ml.ml_setfield(A, 'lbc', ml.ml_neg(1))
    A = ml.ml_setfield(A, 'rbc', 'neumann')
    f = chebfun('exp(sin(x))', d)
    u = ml.ml_dispatch('solvebvp', A, f, pref)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_add(ml.ml_add(ml.diff(u, 2), ml.ml_mtimes(4, ml.diff(u))), u), f)), 1)
    err = ml.ml_set(err, ml.abs(ml.ml_add(ml.ml_get(u, ml.ml_get(d, 1)), 1)), 2)
    err = ml.ml_set(err, ml.abs(ml.feval(ml.diff(u), ml.ml_get(d, 2))), 3)
    d = ml.ml_horzcat(ml.ml_neg(1), 0)
    A = chebop((lambda x, u: ml.ml_add(ml.ml_add(ml.diff(u, 2), ml.ml_mtimes(4, ml.diff(u))), ml.ml_mtimes(200, u))), d)
    A = ml.ml_setfield(A, 'lbc', (lambda u: ml.ml_array(ml.ml_sub(ml.ml_add(ml.diff(u), ml.ml_mtimes(2, u)), 1))))
    A = ml.ml_setfield(A, 'rbc', (lambda u: ml.diff(u)))
    f = chebfun('x.*sin(3*x).^2', d)
    u = ml.ml_dispatch('solvebvp', A, f, pref)
    du = ml.diff(u)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_add(ml.ml_add(ml.diff(u, 2), ml.ml_mtimes(4, ml.diff(u))), ml.ml_mtimes(200, u)), f)), 4)
    err = ml.ml_set(err, ml.abs(ml.ml_sub(ml.ml_add(ml.ml_get(du, ml.ml_get(d, 1)), ml.ml_mtimes(2, ml.ml_get(u, ml.ml_get(d, 1)))), 1)), 5)
    err = ml.ml_set(err, ml.abs(ml.feval(ml.diff(u), ml.ml_get(d, 2))), 6)
    dom = ml.ml_horzcat(ml.ml_neg(2), 1)
    N = chebop((lambda x, u: ml.ml_add(ml.diff(u, 2), u)), dom)
    N = ml.ml_setfield(N, 'bc', (lambda x, u: ml.ml_vertcat(ml.feval(ml.diff(u), 0), ml.sum(u))))
    x = chebfun((lambda x: x), dom)
    rhs = ml.sin(x)
    u = ml.ml_dispatch('solvebvp', N, rhs, pref)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_get(N, x, u), rhs)), 7)
    err = ml.ml_set(err, ml.norm(ml.ml_get(ml.ml_getfield(N, 'bc', False), x, u)), 8)
    dom = ml.ml_horzcat(ml.ml_neg(1), 1)
    N = chebop((lambda x, u: ml.ml_add(ml.diff(u, 2), ml.sin(u))), dom)
    N = ml.ml_setfield(N, 'bc', (lambda x, u: ml.ml_vertcat(ml.feval(ml.diff(u), 0), ml.sum(u))))
    x = chebfun((lambda x: x), dom)
    rhs = ml.sin(x)
    u = ml.ml_dispatch('solvebvp', N, rhs, pref)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_get(N, x, u), rhs)), 9)
    err = ml.ml_set(err, ml.norm(ml.ml_get(ml.ml_getfield(N, 'bc', False), x, u)), 10)
    tol = 1e-10
    pass_ = ml.ml_lt(err, tol)
    return pass_
