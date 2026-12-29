"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop2/test_squarewaveequation.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebop2 = LazySymbol('chebfun_nd.translated.chebop2._class', 'chebop2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_squarewaveequation(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    N = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    d = ml.ml_horzcat(0, 10, 0, 10)
    exact = chebfun2(ml.ml_anon((lambda x, t: ml.ml_add(ml.sin(ml.ml_add(x, t)), ml.sin(ml.ml_sub(x, t)))), '@(x,t)sin(x+t)+sin(x-t)'), d)
    N = chebop2(ml.ml_anon((lambda u: ml.ml_sub(ml.diff(u, 2, 1), ml.diff(u, 2, 2))), '@(u)diff(u,2,1)-diff(u,2,2)'), d)
    N = ml.ml_setfield(N, 'lbc', ml.ml_anon((lambda t: ml.ml_add(ml.sin(t), ml.sin(ml.ml_neg(t)))), '@(t)sin(t)+sin(-t)'))
    N = ml.ml_setfield(N, 'rbc', ml.ml_anon((lambda t: ml.ml_add(ml.sin(ml.ml_add(10, t)), ml.sin(ml.ml_sub(10, t)))), '@(t)sin(10+t)+sin(10-t)'))
    N = ml.ml_setfield(N, 'dbc', ml.ml_anon((lambda x, u: ml.ml_vertcat(ml.ml_sub(u, ml.ml_mtimes(2, ml.sin(x))), ml.diff(u))), '@(x,u)[u-2*sin(x);diff(u)]'))
    u = ml.ml_mldivide(N, 0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact)), ml.ml_mtimes(150, tol)), 1)
    d = ml.ml_horzcat(0, 1, 0, 1)
    exact = chebfun2(ml.ml_anon((lambda x, t: ml.ml_add(ml.sin(ml.ml_add(x, t)), ml.cos(ml.ml_sub(x, t)))), '@(x,t)sin(x+t)+cos(x-t)'), d)
    N = chebop2(ml.ml_anon((lambda u: ml.ml_sub(ml.diff(u, 2, 1), ml.diff(u, 2, 2))), '@(u)diff(u,2,1)-diff(u,2,2)'), d)
    N = ml.ml_setfield(N, 'lbc', ml.ml_anon((lambda t: ml.ml_add(ml.sin(t), ml.cos(ml.ml_neg(t)))), '@(t)sin(t)+cos(-t)'))
    N = ml.ml_setfield(N, 'rbc', ml.ml_anon((lambda t: ml.ml_add(ml.sin(ml.ml_add(1, t)), ml.cos(ml.ml_sub(1, t)))), '@(t)sin(1+t)+cos(1-t)'))
    N = ml.ml_setfield(N, 'dbc', ml.ml_anon((lambda x, u: ml.ml_vertcat(ml.ml_sub(ml.ml_sub(u, ml.sin(x)), ml.cos(x)), ml.ml_sub(ml.ml_sub(ml.diff(u), ml.cos(x)), ml.sin(x)))), '@(x,u)[u-sin(x)-cos(x);diff(u)-cos(x)-sin(x)]'))
    u = ml.ml_mldivide(N, 0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact)), tol), 2)
    d = ml.ml_horzcat(0, ml.pi, 0, ml.pi)
    exact = chebfun2(ml.ml_anon((lambda x, t: ml.sin(ml.ml_add(x, t))), '@(x,t)sin(x+t)'), d)
    N = chebop2(ml.ml_anon((lambda u: ml.ml_sub(ml.diff(u, 2, 1), ml.diff(u, 2, 2))), '@(u)diff(u,2,1)-diff(u,2,2)'), d)
    N = ml.ml_setfield(N, 'lbc', ml.ml_anon((lambda t: ml.sin(t)), '@(t)sin(t)'))
    N = ml.ml_setfield(N, 'rbc', ml.ml_anon((lambda t: ml.sin(ml.ml_add(ml.pi, t))), '@(t)sin(pi+t)'))
    N = ml.ml_setfield(N, 'dbc', ml.ml_anon((lambda x, u: ml.ml_vertcat(ml.ml_sub(u, ml.sin(x)), ml.ml_sub(ml.diff(u), ml.cos(x)))), '@(x,u)[u-sin(x);diff(u)-cos(x)]'))
    u = ml.ml_mldivide(N, 0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact)), ml.ml_mtimes(5, tol)), 3)
    return pass_
