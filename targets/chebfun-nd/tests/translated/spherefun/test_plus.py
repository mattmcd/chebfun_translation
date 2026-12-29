"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spherefun/test_plus.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_plus() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    f1 = ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, x), y))), '@(x,y,z)sin(pi*x.*y)')
    f2 = ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, x), z))), '@(x,y,z)sin(pi*x.*z)')
    g1 = spherefun(f1)
    g2 = spherefun(f2)
    gplus = ml.ml_add(g1, g2)
    fplus = (lambda f1=f1, f2=f2: ml.ml_anon((lambda lam, th: spherefun.sphf2cartf((lambda f1=f1, f2=f2: ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_get(f1, x, y, z), ml.ml_get(f2, x, y, z))), '@(x,y,z)f1(x,y,z)+f2(x,y,z)'))(), lam, th, 0)), '@(lam,th)spherefun.sphf2cartf(@(x,y,z)f1(x,y,z)+f2(x,y,z),lam,th,0)'))()
    lambda_ = ml.rand()
    theta = ml.rand()
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.feval(gplus, theta, lambda_), ml.ml_get(fplus, theta, lambda_))), tol), 1)
    f1 = ml.ml_anon((lambda lam, th: ml.exp(ml.ml_times(ml.ml_times(ml.cos(ml.ml_sub(lam, 1)), ml.sin(th)), ml.cos(th)))), '@(lam,th)exp(cos(lam-1).*sin(th).*cos(th))')
    f2 = ml.ml_anon((lambda lam, th: ml.exp(ml.ml_times(ml.ml_times(ml.sin(ml.ml_sub(lam, 0.35)), ml.sin(th)), ml.cos(th)))), '@(lam,th)exp(sin(lam-0.35).*sin(th).*cos(th))')
    g1 = spherefun(f1)
    g2 = spherefun(f2)
    gplus = ml.ml_add(g1, g2)
    fplus = (lambda f1=f1, f2=f2: ml.ml_anon((lambda lam, th: ml.ml_add(ml.ml_get(f1, lam, th), ml.ml_get(f2, lam, th))), '@(lam,th)f1(lam,th)+f2(lam,th)'))()
    lambda_ = ml.rand()
    theta = ml.rand()
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.feval(gplus, theta, lambda_), ml.ml_get(fplus, theta, lambda_))), tol), 2)
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_add(ml.ml_power(x, 2), ml.ml_power(y, 2)), ml.ml_power(z, 2))), '@(x,y,z)x.^2+y.^2+z.^2'))
    r = ml.rank(f)
    g = f
    for k in ml.ml_iter(ml.ml_colon(1, 10)):
        g = ml.ml_add(g, f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, ml.ml_mtimes(11, f)), ml.inf), ml.ml_mtimes(ml.ml_dispatch('vscale', g), tol)), 3)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.ml_sub(ml.rank(g), r), 0), 4)
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)sin(x.*y.*z)'))
    g = ml.ml_mtimes(2, f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_sub(g, f), f), ml.inf), tol), 5)
    f = spherefun(ml.ml_anon((lambda x, y, z: z), '@(x,y,z)z'))
    g = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_power(z, 3)), '@(x,y,z)z.^3'))
    h = ml.ml_sub(f, g)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.ml_getfield(h, 'nonZeroPoles'), 0), 6)
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_times(z, ml.ml_sub(1, ml.ml_power(z, 2)))), '@(x,y,z)z.*(1-z.^2)'))
    g = spherefun(ml.ml_anon((lambda x, y, z: z), '@(x,y,z)z'))
    h = ml.ml_add(f, g)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.ml_getfield(h, 'nonZeroPoles'), 1), 7)
    h = ml.ml_add(g, f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.ml_getfield(h, 'nonZeroPoles'), 1), 8)
    return pass_
