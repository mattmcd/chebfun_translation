"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spherefun/test_Poisson.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_Poisson() -> Any:
    pass_ = ml.ml_empty()
    m = 40
    n = 40
    tol = ml.ml_mtimes(1e3, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    f = spherefun(ml.ml_anon((lambda lam, th: ml.ml_times(ml.ml_times(ml.ml_mtimes(ml.ml_neg(6), ml.cos(lam)), ml.cos(th)), ml.sin(th))), '@(lam,th)-6*cos(lam).*cos(th).*sin(th)'))
    exact = spherefun(ml.ml_anon((lambda lam, th: ml.ml_times(ml.ml_times(ml.sin(th), ml.cos(th)), ml.cos(lam))), '@(lam,th)sin(th).*cos(th).*cos(lam)'))
    u = spherefun.poisson(f, 0, m, n)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact), ml.inf), tol), 1)
    f = spherefun(ml.ml_anon((lambda lam, th: ml.ml_times(ml.ml_times(ml.ml_mtimes(ml.ml_neg(4), ml.ml_add(ml.ml_mtimes(3, ml.cos(th)), ml.ml_mtimes(5, ml.cos(ml.ml_mtimes(3, th))))), ml.sin(lam)), ml.sin(th))), '@(lam,th)-4*(3*cos(th)+5*cos(3*th)).*sin(lam).*sin(th)'))
    exact = spherefun(ml.ml_anon((lambda lam, th: ml.ml_times(ml.ml_times(ml.ml_mtimes(ml.ml_neg(2), ml.sin(lam)), ml.sin(ml.ml_mtimes(2, th))), ml.ml_power(ml.sin(th), 2))), '@(lam,th)-2*sin(lam).*sin(2*th).*sin(th).^2'))
    u = spherefun.poisson(f, 0, m, n)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact), ml.inf), tol), 2)
    f = spherefun(ml.ml_anon((lambda lam, th: ml.ml_times(ml.ml_times(ml.ml_mtimes(ml.ml_neg(6), ml.ml_add(ml.ml_neg(1), ml.ml_mtimes(5, ml.cos(ml.ml_mtimes(2, th))))), ml.sin(lam)), ml.sin(ml.ml_mtimes(2, th)))), '@(lam,th)-6*(-1+5*cos(2*th)).*sin(lam).*sin(2*th)'))
    exact = spherefun(ml.ml_anon((lambda lam, th: ml.ml_add(ml.ml_sub(ml.ml_times(ml.ml_times(ml.ml_mtimes(ml.ml_neg(2), ml.sin(lam)), ml.sin(ml.ml_mtimes(2, th))), ml.ml_power(ml.sin(th), 2)), ml.ml_times(ml.ml_times(ml.sin(lam), ml.sin(th)), ml.cos(th))), ml.ml_times(ml.ml_times(ml.ml_mtimes(0.5, ml.sin(lam)), ml.sin(ml.ml_mtimes(2, th))), ml.cos(ml.ml_mtimes(2, th))))), '@(lam,th)-2*sin(lam).*sin(2*th).*sin(th).^2-sin(lam).*sin(th).*cos(th)+.5*sin(lam).*sin(2*th).*cos(2*th)'))
    u = spherefun.poisson(f, 0, m, n)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact), ml.inf), tol), 3)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_dispatch('mean2', u)), tol), 4)
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_add(1, x)), '@(x,y,z)1+x'))
    ml.warning('off', 'CHEBFUN:SPHEREFUN:POISSON:meanRHS')
    u = spherefun.poisson(f, 0, 10)
    ml.warning('on', 'CHEBFUN:SPHEREFUN:POISSON:meanRHS')
    g = spherefun(ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'))
    v = spherefun.poisson(g, 0, 10)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, v)), tol), 5)
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(x, y), z)), '@(x,y,z)x.*y.*z'))
    u = spherefun.poisson(f, 1, 10)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_dispatch('mean2', u), 1)), tol), 6)
    return pass_
