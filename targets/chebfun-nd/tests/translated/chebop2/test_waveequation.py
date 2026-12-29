"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop2/test_waveequation.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebop2 = LazySymbol('chebfun_nd.translated.chebop2._class', 'chebop2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_waveequation(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    N = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    d = ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi, 0, 1)
    exact = chebfun2((lambda x, t: ml.sin(ml.ml_add(x, t))), d)
    N = chebop2((lambda u: ml.ml_sub(ml.diff(u, 2, 1), ml.diff(u, 2, 2))), d)
    N = ml.ml_setfield(N, 'lbc', (lambda t: ml.sin(ml.ml_add(ml.ml_neg(ml.pi), t))))
    N = ml.ml_setfield(N, 'rbc', (lambda t: ml.sin(ml.ml_add(ml.pi, t))))
    N = ml.ml_setfield(N, 'dbc', (lambda x, u: ml.ml_vertcat(ml.ml_sub(u, ml.sin(x)), ml.ml_sub(ml.diff(u), ml.cos(x)))))
    u = ml.ml_mldivide(N, 0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact)), ml.ml_mtimes(5, tol)), 1)
    d = ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi, 0, 1)
    exact = chebfun2((lambda x, t: ml.ml_add(ml.sin(ml.ml_add(x, t)), ml.sin(ml.ml_sub(x, t)))), d)
    N = chebop2((lambda u: ml.ml_sub(ml.diff(u, 2, 1), ml.diff(u, 2, 2))), d)
    N = ml.ml_setfield(N, 'lbc', 0)
    N = ml.ml_setfield(N, 'rbc', 0)
    N = ml.ml_setfield(N, 'dbc', (lambda x, u: ml.ml_vertcat(ml.ml_sub(u, ml.ml_mtimes(2, ml.sin(x))), ml.diff(u))))
    u = ml.ml_mldivide(N, 0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact)), ml.ml_mtimes(2, tol)), 2)
    d = ml.ml_horzcat(ml.ml_mtimes(ml.ml_neg(2), ml.pi), ml.ml_mtimes(2, ml.pi), 0, 1)
    c = 2
    exact = chebfun2((lambda c=c: (lambda x, t: ml.ml_add(ml.sin(ml.ml_add(x, ml.ml_mtimes(c, t))), ml.sin(ml.ml_sub(x, ml.ml_mtimes(c, t))))))(), d)
    N = chebop2((lambda c=c: (lambda u: ml.ml_sub(ml.diff(u, 2, 1), ml.ml_mtimes(ml.ml_power(c, 2), ml.diff(u, 2, 2)))))(), d)
    N = ml.ml_setfield(N, 'lbc', 0)
    N = ml.ml_setfield(N, 'rbc', 0)
    N = ml.ml_setfield(N, 'dbc', (lambda x, u: ml.ml_vertcat(ml.ml_sub(u, ml.ml_mtimes(2, ml.sin(x))), ml.diff(u))))
    u = ml.ml_mldivide(N, 0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact)), ml.ml_mtimes(50, tol)), 3)
    d = ml.ml_horzcat(ml.ml_mtimes(ml.ml_neg(2), ml.pi), ml.ml_mtimes(2, ml.pi), 0, 1)
    c = 30
    exact = chebfun2((lambda c=c: (lambda x, t: ml.sin(ml.ml_add(x, ml.ml_mtimes(c, t)))))(), d)
    N = chebop2((lambda c=c: (lambda u: ml.ml_sub(ml.diff(u, 2, 1), ml.ml_mtimes(ml.ml_mpower(c, 2), ml.diff(u, 2, 2)))))(), d)
    N = ml.ml_setfield(N, 'lbc', (lambda c=c: (lambda t: ml.sin(ml.ml_add(ml.ml_mtimes(ml.ml_neg(2), ml.pi), ml.ml_mtimes(c, t)))))())
    N = ml.ml_setfield(N, 'rbc', (lambda c=c: (lambda t: ml.sin(ml.ml_add(ml.ml_mtimes(2, ml.pi), ml.ml_mtimes(c, t)))))())
    N = ml.ml_setfield(N, 'dbc', (lambda c=c: (lambda x, u: ml.ml_vertcat(ml.ml_sub(u, ml.sin(x)), ml.ml_sub(ml.diff(u), ml.ml_mtimes(c, ml.cos(x))))))())
    u = ml.ml_mldivide(N, 0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact)), ml.ml_mtimes(7e3, tol)), 4)
    d = ml.ml_horzcat(ml.ml_mtimes(ml.ml_neg(2), ml.pi), ml.ml_mtimes(2, ml.pi), 1, 2)
    c = 3
    exact = chebfun2((lambda c=c: (lambda x, t: ml.sin(ml.ml_add(x, ml.ml_mtimes(c, t)))))(), d)
    N = chebop2((lambda c=c: (lambda u: ml.ml_sub(ml.diff(u, 2, 1), ml.ml_mtimes(ml.ml_mpower(c, 2), ml.diff(u, 2, 2)))))(), d)
    N = ml.ml_setfield(N, 'lbc', (lambda c=c: (lambda t: ml.sin(ml.ml_add(ml.ml_mtimes(ml.ml_neg(2), ml.pi), ml.ml_mtimes(c, t)))))())
    N = ml.ml_setfield(N, 'rbc', (lambda c=c: (lambda t: ml.sin(ml.ml_add(ml.ml_mtimes(2, ml.pi), ml.ml_mtimes(c, t)))))())
    N = ml.ml_setfield(N, 'dbc', (lambda c=c: (lambda x, u: ml.ml_vertcat(ml.ml_sub(u, ml.sin(ml.ml_add(c, x))), ml.ml_sub(ml.diff(u), ml.ml_mtimes(c, ml.cos(ml.ml_add(x, c)))))))())
    u = ml.ml_mldivide(N, 0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact)), ml.ml_mtimes(40, tol)), 5)
    return pass_
