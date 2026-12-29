"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop2/test_helmholtz.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebop2 = LazySymbol('chebfun_nd.translated.chebop2._class', 'chebop2')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_helmholtz(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    N = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps')
    mu1 = ml.ml_mrdivide(3, ml.pi)
    mu2 = ml.ml_mrdivide(ml.pi, 6)
    lam = ml.ml_add(ml.ml_mpower(mu1, 2), ml.ml_mpower(mu2, 2))
    N = chebop2((lambda lam=lam: ml.ml_anon((lambda u: ml.ml_add(ml.ml_dispatch('laplacian', u), ml.ml_mtimes(lam, u))), '@(u)laplacian(u)+lam*u'))())
    xbc = (lambda mu1=mu1: ml.ml_anon((lambda x: ml.ml_add(ml.cos(ml.ml_mtimes(mu1, x)), ml.sin(ml.ml_mtimes(mu1, x)))), '@(x)cos(mu1*x)+sin(mu1*x)'))()
    ybc = (lambda mu2=mu2: ml.ml_anon((lambda y: ml.ml_add(ml.cos(ml.ml_mtimes(mu2, y)), ml.sin(ml.ml_mtimes(mu2, y)))), '@(y)cos(mu2*y)+sin(mu2*y)'))()
    N = ml.ml_setfield(N, 'lbc', (lambda xbc=xbc, ybc=ybc: ml.ml_anon((lambda y: ml.ml_times(ml.ml_get(xbc, ml.ml_neg(1)), ml.ml_get(ybc, y))), '@(y)xbc(-1).*ybc(y)'))())
    N = ml.ml_setfield(N, 'rbc', (lambda xbc=xbc, ybc=ybc: ml.ml_anon((lambda y: ml.ml_times(ml.ml_get(xbc, 1), ml.ml_get(ybc, y))), '@(y)xbc(1).*ybc(y)'))())
    N = ml.ml_setfield(N, 'ubc', (lambda xbc=xbc, ybc=ybc: ml.ml_anon((lambda x: ml.ml_times(ml.ml_get(xbc, x), ml.ml_get(ybc, 1))), '@(x)xbc(x).*ybc(1)'))())
    N = ml.ml_setfield(N, 'dbc', (lambda xbc=xbc, ybc=ybc: ml.ml_anon((lambda x: ml.ml_times(ml.ml_get(xbc, x), ml.ml_get(ybc, ml.ml_neg(1)))), '@(x)xbc(x).*ybc(-1)'))())
    u = ml.ml_mldivide(N, 0)
    exact = chebfun2((lambda xbc=xbc, ybc=ybc: ml.ml_anon((lambda x, y: ml.ml_times(ml.ml_get(xbc, x), ml.ml_get(ybc, y))), '@(x,y)xbc(x).*ybc(y)'))())
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact)), ml.ml_mtimes(100, tol)), 1)
    mu1 = 1
    mu2 = 2
    lam = ml.ml_add(ml.ml_mpower(mu1, 2), ml.ml_mpower(mu2, 2))
    d = ml.ml_horzcat(ml.ml_neg(2), 3, ml.ml_mrdivide(ml.ml_neg(1), 10), 3)
    N = chebop2((lambda lam=lam: ml.ml_anon((lambda u: ml.ml_add(ml.ml_dispatch('laplacian', u), ml.ml_mtimes(lam, u))), '@(u)laplacian(u)+lam*u'))(), d)
    xbc = (lambda mu1=mu1: ml.ml_anon((lambda x: ml.ml_add(ml.cos(ml.ml_mtimes(mu1, x)), ml.sin(ml.ml_mtimes(mu1, x)))), '@(x)cos(mu1*x)+sin(mu1*x)'))()
    ybc = (lambda mu2=mu2: ml.ml_anon((lambda y: ml.ml_add(ml.cos(ml.ml_mtimes(mu2, y)), ml.sin(ml.ml_mtimes(mu2, y)))), '@(y)cos(mu2*y)+sin(mu2*y)'))()
    N = ml.ml_setfield(N, 'lbc', (lambda d=d, xbc=xbc, ybc=ybc: ml.ml_anon((lambda y: ml.ml_times(ml.ml_get(xbc, ml.ml_get(d, 1)), ml.ml_get(ybc, y))), '@(y)xbc(d(1)).*ybc(y)'))())
    N = ml.ml_setfield(N, 'rbc', (lambda d=d, xbc=xbc, ybc=ybc: ml.ml_anon((lambda y: ml.ml_times(ml.ml_get(xbc, ml.ml_get(d, 2)), ml.ml_get(ybc, y))), '@(y)xbc(d(2)).*ybc(y)'))())
    N = ml.ml_setfield(N, 'dbc', (lambda d=d, xbc=xbc, ybc=ybc: ml.ml_anon((lambda x: ml.ml_times(ml.ml_get(xbc, x), ml.ml_get(ybc, ml.ml_get(d, 3)))), '@(x)xbc(x).*ybc(d(3))'))())
    N = ml.ml_setfield(N, 'ubc', (lambda d=d, xbc=xbc, ybc=ybc: ml.ml_anon((lambda x: ml.ml_times(ml.ml_get(xbc, x), ml.ml_get(ybc, ml.ml_get(d, 4)))), '@(x)xbc(x).*ybc(d(4))'))())
    u = ml.ml_mldivide(N, 0)
    exact = chebfun2((lambda xbc=xbc, ybc=ybc: ml.ml_anon((lambda x, y: ml.ml_times(ml.ml_get(xbc, x), ml.ml_get(ybc, y))), '@(x,y)xbc(x).*ybc(y)'))(), d)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact)), ml.ml_mtimes(3000, tol)), 2)
    mu1 = 12
    mu2 = 10
    lam = ml.ml_add(ml.ml_mpower(mu1, 2), ml.ml_mpower(mu2, 2))
    d = ml.ml_horzcat(ml.ml_neg(2), 3, ml.ml_mrdivide(ml.ml_neg(1), 10), 3)
    N = chebop2((lambda lam=lam: ml.ml_anon((lambda u: ml.ml_add(ml.ml_dispatch('laplacian', u), ml.ml_mtimes(lam, u))), '@(u)laplacian(u)+lam*u'))(), d)
    xbc = (lambda mu1=mu1: ml.ml_anon((lambda x: ml.ml_add(ml.cos(ml.ml_mtimes(mu1, x)), ml.sin(ml.ml_mtimes(mu1, x)))), '@(x)cos(mu1*x)+sin(mu1*x)'))()
    ybc = (lambda mu2=mu2: ml.ml_anon((lambda y: ml.ml_add(ml.cos(ml.ml_mtimes(mu2, y)), ml.sin(ml.ml_mtimes(mu2, y)))), '@(y)cos(mu2*y)+sin(mu2*y)'))()
    N = ml.ml_setfield(N, 'lbc', (lambda d=d, xbc=xbc, ybc=ybc: ml.ml_anon((lambda y: ml.ml_times(ml.ml_get(xbc, ml.ml_get(d, 1)), ml.ml_get(ybc, y))), '@(y)xbc(d(1)).*ybc(y)'))())
    N = ml.ml_setfield(N, 'rbc', (lambda d=d, xbc=xbc, ybc=ybc: ml.ml_anon((lambda y: ml.ml_times(ml.ml_get(xbc, ml.ml_get(d, 2)), ml.ml_get(ybc, y))), '@(y)xbc(d(2)).*ybc(y)'))())
    N = ml.ml_setfield(N, 'dbc', (lambda d=d, xbc=xbc, ybc=ybc: ml.ml_anon((lambda x: ml.ml_times(ml.ml_get(xbc, x), ml.ml_get(ybc, ml.ml_get(d, 3)))), '@(x)xbc(x).*ybc(d(3))'))())
    N = ml.ml_setfield(N, 'ubc', (lambda d=d, xbc=xbc, ybc=ybc: ml.ml_anon((lambda x: ml.ml_times(ml.ml_get(xbc, x), ml.ml_get(ybc, ml.ml_get(d, 4)))), '@(x)xbc(x).*ybc(d(4))'))())
    u = ml.ml_mldivide(N, 0)
    exact = chebfun2((lambda xbc=xbc, ybc=ybc: ml.ml_anon((lambda x, y: ml.ml_times(ml.ml_get(xbc, x), ml.ml_get(ybc, y))), '@(x,y)xbc(x).*ybc(y)'))(), d)
    x = chebpts(100, ml.ml_get(d, ml.ml_colon(1, 2)))
    y = chebpts(100, ml.ml_get(d, ml.ml_colon(3, 4)))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, x, y)
    xx = _out_0
    yy = _out_1
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(u, xx, yy), ml.ml_get(exact, xx, yy)), ml.inf), ml.ml_mtimes(1e9, tol)), 3)
    mu1 = 12
    mu2 = 50
    lam = ml.ml_add(ml.ml_mpower(mu1, 2), ml.ml_mpower(mu2, 2))
    d = ml.ml_horzcat(ml.ml_neg(2), 3, ml.ml_mrdivide(ml.ml_neg(1), 10), 3)
    N = chebop2((lambda lam=lam: ml.ml_anon((lambda u: ml.ml_add(ml.ml_dispatch('laplacian', u), ml.ml_mtimes(lam, u))), '@(u)laplacian(u)+lam*u'))(), d)
    xbc = (lambda mu1=mu1: ml.ml_anon((lambda x: ml.ml_add(ml.cos(ml.ml_mtimes(mu1, x)), ml.sin(ml.ml_mtimes(mu1, x)))), '@(x)cos(mu1*x)+sin(mu1*x)'))()
    ybc = (lambda mu2=mu2: ml.ml_anon((lambda y: ml.ml_add(ml.cos(ml.ml_mtimes(mu2, y)), ml.sin(ml.ml_mtimes(mu2, y)))), '@(y)cos(mu2*y)+sin(mu2*y)'))()
    N = ml.ml_setfield(N, 'lbc', (lambda d=d, xbc=xbc, ybc=ybc: ml.ml_anon((lambda y: ml.ml_times(ml.ml_get(xbc, ml.ml_get(d, 1)), ml.ml_get(ybc, y))), '@(y)xbc(d(1)).*ybc(y)'))())
    N = ml.ml_setfield(N, 'rbc', (lambda d=d, xbc=xbc, ybc=ybc: ml.ml_anon((lambda y: ml.ml_times(ml.ml_get(xbc, ml.ml_get(d, 2)), ml.ml_get(ybc, y))), '@(y)xbc(d(2)).*ybc(y)'))())
    N = ml.ml_setfield(N, 'dbc', (lambda d=d, xbc=xbc, ybc=ybc: ml.ml_anon((lambda x: ml.ml_times(ml.ml_get(xbc, x), ml.ml_get(ybc, ml.ml_get(d, 3)))), '@(x)xbc(x).*ybc(d(3))'))())
    N = ml.ml_setfield(N, 'ubc', (lambda d=d, xbc=xbc, ybc=ybc: ml.ml_anon((lambda x: ml.ml_times(ml.ml_get(xbc, x), ml.ml_get(ybc, ml.ml_get(d, 4)))), '@(x)xbc(x).*ybc(d(4))'))())
    u = ml.ml_mldivide(N, 0)
    exact = chebfun2((lambda xbc=xbc, ybc=ybc: ml.ml_anon((lambda x, y: ml.ml_times(ml.ml_get(xbc, x), ml.ml_get(ybc, y))), '@(x,y)xbc(x).*ybc(y)'))(), d)
    x = chebpts(100, ml.ml_get(d, ml.ml_colon(1, 2)))
    y = chebpts(100, ml.ml_get(d, ml.ml_colon(3, 4)))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, x, y)
    xx = _out_0
    yy = _out_1
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(u, xx, yy), ml.ml_get(exact, xx, yy)), ml.inf), ml.ml_mtimes(1e9, tol)), 4)
    return pass_
