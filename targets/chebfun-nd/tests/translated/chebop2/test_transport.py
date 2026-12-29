"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop2/test_transport.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebop2 = LazySymbol('chebfun_nd.translated.chebop2._class', 'chebop2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_transport(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    N = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    d = ml.ml_horzcat(ml.ml_neg(1), 1, 0, 1)
    exact = chebfun2(ml.ml_anon((lambda x, t: ml.ml_times(ml.exp(ml.ml_neg(x)), ml.exp(t))), '@(x,t)exp(-x).*exp(t)'), d)
    N = chebop2(ml.ml_anon((lambda u: ml.ml_add(ml.ml_dispatch('diffy', u, 1), ml.ml_dispatch('diffx', u, 1))), '@(u)diffy(u,1)+diffx(u,1)'), d)
    N = ml.ml_setfield(N, 'dbc', ml.ml_anon((lambda x: ml.exp(ml.ml_neg(x))), '@(x)exp(-x)'))
    N = ml.ml_setfield(N, 'lbc', ml.ml_anon((lambda t: ml.ml_times(ml.exp(1), ml.exp(t))), '@(t)exp(1).*exp(t)'))
    u = ml.ml_mldivide(N, 0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact)), ml.ml_mtimes(2, tol)), 1)
    d = ml.ml_horzcat(0, 1, 0, 1)
    exact = chebfun2(ml.ml_anon((lambda x, t: ml.ml_times(ml.exp(ml.ml_neg(x)), ml.exp(t))), '@(x,t)exp(-x).*exp(t)'), d)
    N = chebop2(ml.ml_anon((lambda u: ml.ml_add(ml.ml_dispatch('diffy', u, 1), ml.ml_dispatch('diffx', u, 1))), '@(u)diffy(u,1)+diffx(u,1)'), d)
    N = ml.ml_setfield(N, 'dbc', ml.ml_anon((lambda x: ml.exp(ml.ml_neg(x))), '@(x)exp(-x)'))
    N = ml.ml_setfield(N, 'lbc', ml.ml_anon((lambda t: ml.exp(t)), '@(t)exp(t)'))
    u = ml.ml_mldivide(N, 0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact)), tol), 2)
    d = ml.ml_horzcat(ml.ml_neg(1), 1, 0, 1)
    exact = chebfun2(ml.ml_anon((lambda x, t: ml.ml_add(ml.ml_times(ml.exp(ml.ml_neg(x)), ml.exp(t)), ml.ml_times(ml.exp(ml.ml_mtimes(ml.ml_neg(0.5), x)), ml.exp(ml.ml_mtimes(0.5, t))))), '@(x,t)exp(-x).*exp(t)+exp(-.5*x).*exp(.5*t)'), d)
    N = chebop2(ml.ml_anon((lambda u: ml.ml_add(ml.ml_dispatch('diffy', u, 1), ml.ml_dispatch('diffx', u, 1))), '@(u)diffy(u,1)+diffx(u,1)'), d)
    N = ml.ml_setfield(N, 'dbc', ml.ml_anon((lambda x: ml.ml_add(ml.exp(ml.ml_neg(x)), ml.exp(ml.ml_mtimes(ml.ml_neg(0.5), x)))), '@(x)exp(-x)+exp(-.5*x)'))
    N = ml.ml_setfield(N, 'lbc', ml.ml_anon((lambda t: ml.ml_add(ml.ml_times(ml.exp(1), ml.exp(t)), ml.ml_times(ml.exp(0.5), ml.exp(ml.ml_mtimes(0.5, t))))), '@(t)exp(1).*exp(t)+exp(.5).*exp(.5*t)'))
    u = ml.ml_mldivide(N, 0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact)), ml.ml_mtimes(5, tol)), 3)
    d = ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi, 0, 1)
    exact = chebfun2(ml.ml_anon((lambda x, t: ml.ml_times(ml.exp(x), ml.exp(ml.ml_mtimes(ml.ml_neg(5), t)))), '@(x,t)exp(x).*exp(-5*t)'), d)
    N = chebop2(ml.ml_anon((lambda u: ml.ml_add(ml.ml_dispatch('diffy', u, 1), ml.ml_mtimes(5, ml.ml_dispatch('diffx', u, 1)))), '@(u)diffy(u,1)+5*diffx(u,1)'), d)
    N = ml.ml_setfield(N, 'dbc', ml.ml_anon((lambda x: ml.exp(x)), '@(x)exp(x)'))
    N = ml.ml_setfield(N, 'lbc', ml.ml_anon((lambda t: ml.ml_times(ml.exp(ml.ml_neg(ml.pi)), ml.exp(ml.ml_mtimes(ml.ml_neg(5), t)))), '@(t)exp(-pi).*exp(-5*t)'))
    u = ml.ml_mldivide(N, 0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact)), ml.ml_mtimes(10, tol)), 4)
    d = ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi, 0, 100)
    exact = chebfun2(ml.ml_anon((lambda x, t: ml.ml_times(ml.exp(x), ml.exp(ml.ml_mrdivide(ml.ml_neg(t), 10)))), '@(x,t)exp(x).*exp(-t/10)'), d)
    N = chebop2(ml.ml_anon((lambda u: ml.ml_add(ml.ml_dispatch('diffy', u, 1), ml.ml_mtimes(0.1, ml.ml_dispatch('diffx', u, 1)))), '@(u)diffy(u,1)+.1*diffx(u,1)'), d)
    N = ml.ml_setfield(N, 'dbc', ml.ml_anon((lambda x: ml.exp(x)), '@(x)exp(x)'))
    N = ml.ml_setfield(N, 'lbc', ml.ml_anon((lambda t: ml.ml_times(ml.exp(ml.ml_neg(ml.pi)), ml.exp(ml.ml_mrdivide(ml.ml_neg(t), 10)))), '@(t)exp(-pi).*exp(-t/10)'))
    u = ml.ml_mldivide(N, 0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact)), ml.ml_mtimes(1e4, tol)), 5)
    return pass_
