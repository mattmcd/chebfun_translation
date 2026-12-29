"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfun/test_Poisson.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_Poisson() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(2e3, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    tru = ml.ml_anon((lambda t, r: ml.exp(ml.ml_sub(ml.ml_times(ml.ml_neg(r), ml.cos(t)), ml.ml_times(ml.ml_power(r, 2), ml.sin(ml.ml_mtimes(2, t)))))), '@(t,r)exp(-r.*cos(t)-r.^2.*sin(2*t))')
    tru = diskfun(tru, 'polar')
    bc = ml.ml_anon((lambda t, r: ml.exp(ml.ml_sub(ml.ml_neg(ml.cos(t)), ml.sin(ml.ml_mtimes(2, t))))), '@(t,r)exp(-cos(t)-sin(2*t))')
    rhs = ml.ml_dispatch('laplacian', tru)
    u = diskfun.poisson(rhs, bc, 100)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, tru)), ml.ml_mtimes(2e4, tol)), 1)
    rhs = ml.ml_dispatch('coeffs2', rhs)
    u2 = diskfun.poisson(rhs, bc, 100)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u2, u)), tol), 2)
    bc = ml.ml_anon((lambda th: ml.ml_mtimes(0, th)), '@(th)0*th')
    f = ml.ml_anon((lambda th, r: ml.ml_add(ml.ml_neg(1), ml.ml_mtimes(0, th))), '@(th,r)-1+0*th')
    u = diskfun.poisson(f, bc, 100)
    exact = diskfun(ml.ml_anon((lambda t, r: ml.ml_add(ml.ml_mtimes(ml.ml_neg(0.25), ml.ml_power(r, 2)), 0.25)), '@(t,r)-.25*r.^2+.25'), 'polar')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact)), tol), 3)
    lam = 5.52007811028631
    rhs = ml.ml_mtimes(ml.ml_neg(ml.ml_mpower(lam, 2)), diskfun.harmonic(0, 2))
    tru = diskfun.harmonic(0, 2)
    u = diskfun.poisson(rhs, ml.ml_anon((lambda t: ml.ml_mtimes(0, t)), '@(t)0*t'), 100)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(tru, u)), tol), 4)
    return pass_
