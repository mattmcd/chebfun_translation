"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfun/test_curl.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')
diskfunv = LazySymbol('chebfun_nd.translated.diskfunv._class', 'diskfunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_curl() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(1e2, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    u = diskfun(ml.ml_anon((lambda x, y: ml.ml_times(x, y)), '@(x,y)x.*y'))
    u = ml.ml_dispatch('curl', u)
    pass_ = ml.ml_set_cow(pass_, ml.isa(u, 'diskfunv'), 1)
    f = diskfun(ml.ml_anon((lambda x, y: ml.ml_mtimes(0, x)), '@(x,y)0*x'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_dispatch('curl', f)), tol), 2)
    u = ml.ml_dispatch('curl', diskfun(ml.ml_anon((lambda x, y: ml.ml_sub(ml.ml_power(x, 2), ml.ml_power(y, 3))), '@(x,y)(x.^2-y.^3)')))
    f = diskfun(ml.ml_anon((lambda x, y: ml.ml_mtimes(ml.ml_neg(3), ml.ml_power(y, 2))), '@(x,y)-3*y.^2'))
    g = diskfun(ml.ml_anon((lambda x, y: ml.ml_mtimes(ml.ml_neg(2), x)), '@(x,y)-2*x'))
    exact = diskfunv(f, g)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact)), tol), 3)
    u = ml.ml_dispatch('curl', diskfun(ml.ml_anon((lambda x, y: ml.cos(ml.ml_mtimes(4, x))), '@(x,y)cos(4*x)')))
    f = diskfun(ml.ml_anon((lambda x, y: ml.ml_mtimes(0, x)), '@(x,y)0*x'))
    g = diskfun(ml.ml_anon((lambda x, y: ml.ml_mtimes(4, ml.sin(ml.ml_mtimes(4, x)))), '@(x,y)4*sin(4*x)'))
    exact = diskfunv(f, g)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact)), ml.ml_mtimes(10, tol)), 4)
    u = ml.ml_dispatch('curl', diskfun(ml.ml_anon((lambda x, y: ml.ml_times(ml.cos(ml.ml_mtimes(4, ml.ml_power(x, 2))), ml.sin(y))), '@(x,y)cos(4*x.^2).*sin(y)')))
    f = diskfun(ml.ml_anon((lambda x, y: ml.ml_times(ml.cos(ml.ml_mtimes(4, ml.ml_power(x, 2))), ml.cos(y))), '@(x,y)cos(4*x.^2).*cos(y)'))
    g = diskfun(ml.ml_anon((lambda x, y: ml.ml_times(ml.ml_times(ml.ml_mtimes(8, x), ml.sin(ml.ml_mtimes(4, ml.ml_power(x, 2)))), ml.sin(y))), '@(x,y)8*x.*sin(4*x.^2).*sin(y)'))
    exact = diskfunv(f, g)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact)), ml.ml_mtimes(30, tol)), 5)
    return pass_
