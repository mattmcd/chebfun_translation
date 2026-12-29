"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop2/test_rhs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebop2 = LazySymbol('chebfun_nd.translated.chebop2._class', 'chebop2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_rhs(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    N = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    d = ml.ml_horzcat(0, ml.pi, 0, ml.pi)
    N = chebop2(ml.ml_anon((lambda u: ml.ml_dispatch('laplacian', u)), '@(u)laplacian(u)'), d)
    N = ml.ml_setfield(N, 'lbc', 0)
    N = ml.ml_setfield(N, 'rbc', ml.ml_anon((lambda y: ml.ml_rdivide(ml.ml_mtimes(ml.pi, ml.ml_power(y, 3)), 6)), '@(y)pi*y.^3./6'))
    N = ml.ml_setfield(N, 'dbc', 0)
    N = ml.ml_setfield(N, 'ubc', ml.ml_anon((lambda x: ml.ml_add(ml.ml_mrdivide(ml.ml_mtimes(x, ml.ml_mpower(ml.pi, 3)), 6), ml.ml_times(ml.sin(x), ml.sinh(ml.pi)))), '@(x)x*pi^3/6+sin(x).*sinh(pi)'))
    rhs = chebfun2(ml.ml_anon((lambda x, y: ml.ml_times(x, y)), '@(x,y)x.*y'), d)
    u = ml.ml_mldivide(N, rhs)
    exact = chebfun2(ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_mrdivide(ml.ml_times(x, ml.ml_power(y, 3)), 6), ml.ml_times(ml.sin(x), ml.sinh(y)))), '@(x,y)x.*y.^3/6+sin(x).*sinh(y)'), d)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact)), ml.ml_mtimes(10, tol)), 1)
    d = ml.ml_horzcat(0, ml.pi, 0, ml.pi)
    N = chebop2(ml.ml_anon((lambda u: ml.ml_dispatch('laplacian', u)), '@(u)laplacian(u)'), d)
    N = ml.ml_setfield(N, 'lbc', 0)
    N = ml.ml_setfield(N, 'rbc', ml.ml_anon((lambda y: ml.ml_add(ml.ml_rdivide(ml.ml_mtimes(ml.ml_mpower(ml.pi, 4), y), 12), ml.ml_mtimes(ml.sinh(ml.pi), ml.ml_add(ml.cos(y), ml.sin(y))))), '@(y)pi^4*y./12+sinh(pi)*(cos(y)+sin(y))'))
    N = ml.ml_setfield(N, 'dbc', ml.ml_anon((lambda x: ml.sinh(x)), '@(x)sinh(x)'))
    N = ml.ml_setfield(N, 'ubc', ml.ml_anon((lambda x: ml.ml_sub(ml.ml_mrdivide(ml.ml_mtimes(ml.pi, ml.ml_power(x, 4)), 12), ml.sinh(x))), '@(x)pi*x.^4/12-sinh(x)'))
    rhs = chebfun2(ml.ml_anon((lambda x, y: ml.ml_times(ml.ml_power(x, 2), y)), '@(x,y)x.^2.*y'), d)
    u = ml.ml_mldivide(N, rhs)
    exact = chebfun2(ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_rdivide(ml.ml_times(ml.ml_power(x, 4), y), 12), ml.ml_times(ml.sinh(x), ml.ml_add(ml.cos(y), ml.sin(y))))), '@(x,y)x.^4.*y./12+sinh(x).*(cos(y)+sin(y))'), d)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact)), ml.ml_mtimes(10, tol)), 2)
    d = ml.ml_horzcat(0, ml.pi, 0, 1)
    exact = chebfun2(ml.ml_anon((lambda x, y: ml.ml_add(ml.real(ml.exp(ml.ml_add(x, ml.ml_mtimes(1j, y)))), ml.ml_times(ml.ml_power(x, 3), ml.ml_power(y, 3)))), '@(x,y)real(exp(x+1i*y))+x.^3.*y.^3'), d)
    N = chebop2(ml.ml_anon((lambda u: ml.ml_dispatch('laplacian', u)), '@(u)laplacian(u)'), d)
    N = ml.ml_setfield(N, 'lbc', ml.ml_get(exact, ml.ml_get(d, 1), ml.ML_COLON))
    N = ml.ml_setfield(N, 'rbc', ml.ml_get(exact, ml.ml_get(d, 2), ml.ML_COLON))
    N = ml.ml_setfield(N, 'dbc', ml.ml_get(exact, ml.ML_COLON, ml.ml_get(d, 3)))
    N = ml.ml_setfield(N, 'ubc', ml.ml_get(exact, ml.ML_COLON, ml.ml_get(d, 4)))
    u = ml.ml_mldivide(N, chebfun2(ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_times(ml.ml_mtimes(6, x), ml.ml_power(y, 3)), ml.ml_times(ml.ml_mtimes(6, y), ml.ml_power(x, 3)))), '@(x,y)6*x.*y.^3+6*y.*x.^3'), d))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact)), ml.ml_mtimes(10, tol)), 3)
    return pass_
