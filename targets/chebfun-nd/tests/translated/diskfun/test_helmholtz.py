"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfun/test_helmholtz.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_helmholtz() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(2e3, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    tru = ml.ml_anon((lambda t, r: ml.exp(ml.ml_sub(ml.ml_times(ml.ml_neg(r), ml.cos(t)), ml.ml_times(ml.ml_power(r, 2), ml.sin(ml.ml_mtimes(2, t)))))), '@(t,r)exp(-r.*cos(t)-r.^2.*sin(2*t))')
    tru = diskfun(tru, 'polar')
    bc = ml.ml_anon((lambda t, r: ml.exp(ml.ml_sub(ml.ml_neg(ml.cos(t)), ml.sin(ml.ml_mtimes(2, t))))), '@(t,r)exp(-cos(t)-sin(2*t))')
    rhs = ml.ml_dispatch('laplacian', tru)
    u = diskfun.poisson(rhs, bc, 100)
    v = diskfun.helmholtz(rhs, 0, bc, 100)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(v, tru)), ml.ml_mtimes(2e4, tol)), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(v, u)), ml.ml_mtimes(2e4, tol)), 2)
    k = ml.ml_horzcat(0.05, 0.25, 1, ml.pi, 7)
    for j in ml.ml_iter(ml.ml_colon(1, 5)):
        utru = diskfun(ml.ml_anon((lambda x, y: ml.ml_add(ml.cos(ml.ml_sub(ml.ml_mtimes(5, ml.ml_add(x, y)), 0.2)), ml.sin(ml.ml_times(ml.ml_mtimes(3, x), y)))), '@(x,y)cos(5*(x+y)-.2)+sin(3*x.*y)'))
        f = ml.ml_add(ml.ml_dispatch('lap', utru), ml.ml_mtimes(ml.ml_mpower(ml.ml_get(k, j), 2), utru))
        bc = ml.ml_get(utru, ml.ML_COLON, 1)
        u = diskfun.helmholtz(f, ml.ml_get(k, j), bc, 257, 256)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(utru, u)), ml.ml_mtimes(5e4, tol)), ml.ml_add(j, 2))
    K = ml.sqrt(2)
    utru = diskfun(ml.ml_anon((lambda t, r: ml.ml_sub(ml.cos(ml.ml_times(ml.ml_power(r, 5), ml.sin(ml.ml_mtimes(5, t)))), ml.ml_power(r, 2))), '@(t,r)cos(r.^5.*sin(5*t))-(r).^2'), 'polar')
    bc = ml.ml_get(utru, ml.ML_COLON, 1)
    rhs = ml.ml_add(ml.ml_dispatch('lap', utru), ml.ml_mtimes(ml.ml_mpower(K, 2), utru))
    rhs = ml.ml_dispatch('coeffs2', rhs)
    u = diskfun.helmholtz(rhs, K, bc, 100)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, utru)), tol), 8)
    K = 2
    rhs = ml.ml_anon((lambda t, r: ml.ml_add(ml.ml_mtimes(3, ml.cos(ml.ml_times(r, ml.cos(t)))), ml.cos(ml.ml_times(r, ml.sin(t))))), '@(t,r)3*cos(r.*cos(t))+cos(r.*sin(t))')
    utru = ml.ml_mtimes(ml.ml_mrdivide(1, 3), diskfun(rhs, 'polar'))
    bc = ml.ml_get(utru, ml.ML_COLON, 1)
    u = diskfun.helmholtz(rhs, K, bc, 100)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, utru)), tol), 9)
    lam = ml.ml_mpower(5.52007811028631, 2)
    K = ml.sqrt(ml.ml_add(lam, 1))
    rhs = diskfun.harmonic(0, 2)
    u = diskfun.helmholtz(rhs, K, ml.ml_anon((lambda t: ml.ml_mtimes(0, t)), '@(t)0*t'), 100)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, rhs)), tol), 10)
    return pass_
