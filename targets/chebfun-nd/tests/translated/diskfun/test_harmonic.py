"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfun/test_harmonic.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_harmonic() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(3e2, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    F = diskfun(ml.ml_anon((lambda t, r: ml.ml_times(ml.ml_mtimes(ml.ml_mrdivide(ml.sqrt(2), ml.ml_mtimes(ml.sqrt(ml.pi), ml.abs(ml.besselj(ml.ml_add(5, 1), 15.7001740797116)))), ml.besselj(5, ml.ml_mtimes(15.7001740797116, r))), ml.cos(ml.ml_mtimes(5, t)))), '@(t,r)sqrt(2)/(sqrt(pi)*abs(besselj(5+1,15.7001740797116)))*besselj(5,15.7001740797116*r).*cos(5*t)'), 'polar')
    G = diskfun.harmonic(5, 3)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(F, G)), tol), 1)
    F = diskfun(ml.ml_anon((lambda t, r: ml.ml_times(ml.ml_mtimes(ml.ml_mrdivide(ml.sqrt(2), ml.ml_mtimes(ml.sqrt(ml.pi), ml.abs(ml.besselj(ml.ml_add(5, 1), 15.7001740797116)))), ml.besselj(5, ml.ml_mtimes(15.7001740797116, r))), ml.sin(ml.ml_mtimes(5, t)))), '@(t,r)sqrt(2)/(sqrt(pi)*abs(besselj(5+1,15.7001740797116)))*besselj(5,15.7001740797116*r).*sin(5*t)'), 'polar')
    G = diskfun.harmonic(ml.ml_neg(5), 3)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(F, G)), tol), 2)
    F = diskfun(ml.ml_anon((lambda t, r: ml.ml_mtimes(ml.ml_mrdivide(ml.sqrt(2), ml.ml_mtimes(ml.sqrt(ml.ml_mtimes(2, ml.pi)), ml.abs(ml.besselj(ml.ml_add(0, 1), 14.9309177084877)))), ml.besselj(0, ml.ml_mtimes(14.9309177084877, r)))), '@(t,r)sqrt(2)/(sqrt(2*pi)*abs(besselj(0+1,14.9309177084877)))*besselj(0,14.9309177084877*r)'), 'polar')
    G = diskfun.harmonic(0, 5)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(F, G)), tol), 3)
    A = diskfun.harmonic(29, 10)
    B = diskfun.harmonic(6, 23)
    C = diskfun.harmonic(ml.ml_neg(4), 3)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_dispatch('sum2', ml.ml_times(A, A)), 1)), tol), 4)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_dispatch('sum2', ml.ml_times(B, B)), 1)), tol), 5)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_dispatch('sum2', ml.ml_times(A, B))), tol), 6)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_dispatch('sum2', ml.ml_times(A, C))), tol), 7)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_dispatch('sum2', ml.ml_times(C, C)), 1)), tol), 8)
    A = diskfun.harmonic(10, 8, 'neumann')
    B = diskfun.harmonic(ml.ml_neg(4), 3, 'neumann')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_dispatch('sum2', ml.ml_times(A, A)), 1)), tol), 8)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_dispatch('sum2', ml.ml_times(B, B)), 1)), tol), 9)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_dispatch('sum2', ml.ml_times(A, B))), tol), 10)
    return pass_
