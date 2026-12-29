"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop2/test_linearKDV.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebop2 = LazySymbol('chebfun_nd.translated.chebop2._class', 'chebop2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_linearKDV(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    N = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    d = ml.ml_horzcat(ml.ml_neg(1), 1, 0, 1)
    exact = chebfun2(ml.ml_anon((lambda x, t: ml.ml_times(ml.exp(ml.ml_neg(t)), ml.exp(x))), '@(x,t)exp(-t).*exp(x)'), d)
    N = chebop2(ml.ml_anon((lambda u: ml.ml_add(ml.ml_dispatch('diffy', u), ml.ml_dispatch('diffx', u, 3))), '@(u)diffy(u)+diffx(u,3)'), d)
    N = ml.ml_setfield(N, 'dbc', ml.ml_anon((lambda x: ml.exp(x)), '@(x)exp(x)'))
    N = ml.ml_setfield(N, 'rbc', ml.ml_anon((lambda t, u: ml.ml_vertcat(ml.ml_sub(u, ml.ml_times(ml.exp(ml.ml_neg(t)), ml.exp(1))), ml.ml_sub(ml.diff(u), ml.ml_times(ml.exp(ml.ml_neg(t)), ml.exp(1))))), '@(t,u)[u-exp(-t).*exp(1);diff(u)-exp(-t).*exp(1)]'))
    N = ml.ml_setfield(N, 'lbc', ml.ml_anon((lambda t: ml.ml_times(ml.exp(ml.ml_neg(t)), ml.exp(ml.ml_neg(1)))), '@(t)exp(-t).*exp(-1)'))
    u = ml.ml_mldivide(N, 0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact)), tol), 1)
    d = ml.ml_horzcat(ml.ml_neg(1), 1, 0, 1)
    exact = chebfun2(ml.ml_anon((lambda x, t: ml.ml_times(ml.exp(ml.ml_neg(t)), ml.exp(x))), '@(x,t)exp(-t).*exp(x)'), d)
    N = chebop2(ml.ml_anon((lambda u: ml.ml_add(ml.ml_dispatch('diffy', u), ml.ml_dispatch('diffx', u, 3))), '@(u)diffy(u)+diffx(u,3)'), d)
    N = ml.ml_setfield(N, 'dbc', ml.ml_anon((lambda x: ml.exp(x)), '@(x)exp(x)'))
    N = ml.ml_setfield(N, 'rbc', ml.ml_anon((lambda t, u: ml.ml_vertcat(ml.ml_sub(u, ml.ml_times(ml.exp(ml.ml_neg(t)), ml.exp(1))), ml.ml_sub(ml.diff(u), ml.ml_times(ml.exp(ml.ml_neg(t)), ml.exp(1))))), '@(t,u)[u-exp(-t).*exp(1);diff(u)-exp(-t).*exp(1)]'))
    N = ml.ml_setfield(N, 'lbc', ml.ml_anon((lambda t, u: ml.ml_sub(ml.diff(u), ml.ml_times(ml.exp(ml.ml_neg(t)), ml.exp(ml.ml_neg(1))))), '@(t,u)diff(u)-exp(-t).*exp(-1)'))
    u = ml.ml_mldivide(N, 0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact)), ml.ml_mtimes(2, tol)), 2)
    d = ml.ml_horzcat(ml.ml_neg(1), 1, 0, 1)
    exact = chebfun2(ml.ml_anon((lambda x, t: ml.ml_times(ml.exp(ml.ml_neg(t)), ml.exp(x))), '@(x,t)exp(-t).*exp(x)'), d)
    N = chebop2(ml.ml_anon((lambda u: ml.ml_add(ml.ml_dispatch('diffy', u), ml.ml_dispatch('diffx', u, 3))), '@(u)diffy(u)+diffx(u,3)'), d)
    N = ml.ml_setfield(N, 'dbc', ml.ml_anon((lambda x: ml.exp(x)), '@(x)exp(x)'))
    N = ml.ml_setfield(N, 'rbc', ml.ml_anon((lambda t, u: ml.ml_vertcat(ml.ml_sub(u, ml.ml_times(ml.exp(ml.ml_neg(t)), ml.exp(1))), ml.ml_sub(ml.diff(u, 2), ml.ml_times(ml.exp(ml.ml_neg(t)), ml.exp(1))))), '@(t,u)[u-exp(-t).*exp(1);diff(u,2)-exp(-t).*exp(1)]'))
    N = ml.ml_setfield(N, 'lbc', ml.ml_anon((lambda t, u: ml.ml_sub(ml.diff(u), ml.ml_times(ml.exp(ml.ml_neg(t)), ml.exp(ml.ml_neg(1))))), '@(t,u)diff(u)-exp(-t).*exp(-1)'))
    u = ml.ml_mldivide(N, 0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact)), ml.ml_mtimes(300, tol)), 3)
    d = ml.ml_horzcat(ml.ml_neg(1), 1, 0, 1)
    exact = chebfun2(ml.ml_anon((lambda x, t: ml.ml_times(ml.exp(ml.ml_neg(t)), ml.exp(x))), '@(x,t)exp(-t).*exp(x)'), d)
    N = chebop2(ml.ml_anon((lambda u: ml.ml_add(ml.ml_dispatch('diffy', u), ml.ml_dispatch('diffx', u, 3))), '@(u)diffy(u)+diffx(u,3)'), d)
    N = ml.ml_setfield(N, 'dbc', ml.ml_anon((lambda x: ml.exp(x)), '@(x)exp(x)'))
    N = ml.ml_setfield(N, 'rbc', ml.ml_anon((lambda t, u: ml.ml_vertcat(ml.ml_sub(u, ml.ml_times(ml.exp(ml.ml_neg(t)), ml.exp(1))), ml.ml_sub(ml.diff(u, 2), ml.ml_times(ml.exp(ml.ml_neg(t)), ml.exp(1))))), '@(t,u)[u-exp(-t).*exp(1);diff(u,2)-exp(-t).*exp(1)]'))
    N = ml.ml_setfield(N, 'lbc', ml.ml_anon((lambda t, u: ml.ml_sub(u, ml.ml_times(ml.exp(ml.ml_neg(t)), ml.exp(ml.ml_neg(1))))), '@(t,u)u-exp(-t).*exp(-1)'))
    u = ml.ml_mldivide(N, 0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact)), ml.ml_mtimes(100, tol)), 4)
    return pass_
