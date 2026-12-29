"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop2/test_schrodinger.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebop2 = LazySymbol('chebfun_nd.translated.chebop2._class', 'chebop2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_schrodinger(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    N = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    V = 1
    w = 2
    k = ml.sqrt(ml.ml_sub(w, V))
    d = ml.ml_horzcat(ml.ml_neg(10), 10, 0, 1)
    exact = chebfun2((lambda k=k, w=w: ml.ml_anon((lambda x, t: ml.exp(ml.ml_mtimes(1j, ml.ml_sub(ml.ml_mtimes(k, x), ml.ml_mtimes(w, t))))), '@(x,t)exp(1i*(k*x-w*t))'))(), d)
    N = chebop2((lambda V=V: ml.ml_anon((lambda u: ml.ml_sub(ml.ml_add(ml.ml_mtimes(1j, ml.diff(u, 1, 1)), ml.diff(u, 2, 2)), ml.ml_mtimes(V, u))), '@(u)1i*diff(u,1,1)+diff(u,2,2)-V*u'))(), d)
    N = ml.ml_setfield(N, 'lbc', ml.ml_get(exact, ml.ml_get(d, 1), ml.ML_COLON))
    N = ml.ml_setfield(N, 'rbc', ml.ml_get(exact, ml.ml_get(d, 2), ml.ML_COLON))
    N = ml.ml_setfield(N, 'dbc', ml.ml_get(exact, ml.ML_COLON, ml.ml_get(d, 3)))
    u = ml.ml_mldivide(N, 0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact)), ml.ml_mtimes(10, tol)), 1)
    V = 1
    w = 2
    k = ml.sqrt(ml.ml_sub(w, V))
    d = ml.ml_horzcat(ml.ml_neg(10), 10, 0, 1)
    exact = chebfun2((lambda k=k, w=w: ml.ml_anon((lambda x, t: ml.ml_add(ml.exp(ml.ml_mtimes(1j, ml.ml_sub(ml.ml_mtimes(k, x), ml.ml_mtimes(w, t)))), ml.exp(ml.ml_mtimes(1j, ml.ml_sub(ml.ml_mtimes(ml.ml_neg(k), x), ml.ml_mtimes(w, t)))))), '@(x,t)exp(1i*(k*x-w*t))+exp(1i*(-k*x-w*t))'))(), d)
    N = chebop2((lambda V=V: ml.ml_anon((lambda u: ml.ml_sub(ml.ml_add(ml.ml_mtimes(1j, ml.diff(u, 1, 1)), ml.diff(u, 2, 2)), ml.ml_mtimes(V, u))), '@(u)1i*diff(u,1,1)+diff(u,2,2)-V*u'))(), d)
    N = ml.ml_setfield(N, 'lbc', ml.ml_get(exact, ml.ml_get(d, 1), ml.ML_COLON))
    N = ml.ml_setfield(N, 'rbc', ml.ml_get(exact, ml.ml_get(d, 2), ml.ML_COLON))
    N = ml.ml_setfield(N, 'dbc', ml.ml_get(exact, ml.ML_COLON, ml.ml_get(d, 3)))
    u = ml.ml_mldivide(N, 0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact)), ml.ml_mtimes(10, tol)), 2)
    V = 2
    w = 1
    k = ml.sqrt(ml.ml_sub(w, V))
    d = ml.ml_horzcat(ml.ml_neg(1), 1, 0, 1)
    exact = chebfun2((lambda k=k, w=w: ml.ml_anon((lambda x, t: ml.exp(ml.ml_mtimes(1j, ml.ml_sub(ml.ml_mtimes(k, x), ml.ml_mtimes(w, t))))), '@(x,t)exp(1i*(k*x-w*t))'))(), d)
    N = chebop2((lambda V=V: ml.ml_anon((lambda u: ml.ml_sub(ml.ml_add(ml.ml_mtimes(1j, ml.diff(u, 1, 1)), ml.diff(u, 2, 2)), ml.ml_mtimes(V, u))), '@(u)1i*diff(u,1,1)+diff(u,2,2)-V*u'))(), d)
    N = ml.ml_setfield(N, 'lbc', ml.ml_get(exact, ml.ml_get(d, 1), ml.ML_COLON))
    N = ml.ml_setfield(N, 'rbc', ml.ml_get(exact, ml.ml_get(d, 2), ml.ML_COLON))
    N = ml.ml_setfield(N, 'dbc', ml.ml_get(exact, ml.ML_COLON, ml.ml_get(d, 3)))
    u = ml.ml_mldivide(N, 0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact)), tol), 3)
    return pass_
