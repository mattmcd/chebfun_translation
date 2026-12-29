"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfunv/test_curl.m via matlab-backends (NumPy)."""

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
    tol = ml.ml_mtimes(2e3, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    u = diskfunv()
    f = ml.ml_dispatch('curl', u)
    pass_ = ml.ml_set_cow(pass_, ml.ml_and(ml.isempty(f), ml.isa(f, 'diskfunv')), 1)
    u = diskfunv(ml.ml_anon((lambda t, r: ml.ml_times(r, ml.cos(t))), '@(t,r)r.*cos(t)'), ml.ml_anon((lambda t, r: ml.ml_times(r, ml.sin(t))), '@(t,r)r.*sin(t)'), 'polar')
    f = ml.ml_dispatch('curl', u)
    pass_ = ml.ml_set_cow(pass_, ml.isa(f, 'diskfun'), 2)
    F = diskfunv(ml.ml_anon((lambda x, y: ml.cos(x)), '@(x,y)cos(x)'), ml.ml_anon((lambda x, y: ml.sin(y)), '@(x,y)sin(y)'))
    curlF = ml.ml_sub(ml.diff(ml.ml_get(F, 2), 1, 1), ml.diff(ml.ml_get(F, 1), 2, 1))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(curlF, ml.ml_dispatch('curl', F))), tol), 3)
    f = diskfun(ml.ml_anon((lambda x, y: ml.ml_mtimes(0, x)), '@(x,y)0*x'))
    u = diskfunv(f, f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_dispatch('curl', u)), tol), 4)
    f = diskfun(ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_add(ml.cos(ml.ml_add(x, ml.ml_power(y, 2))), ml.sin(y)), y)), '@(x,y)cos(x+y.^2)+sin(y)+y'))
    F = ml.ml_dispatch('gradient', f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_dispatch('curl', F)), ml.ml_mtimes(1e3, tol)), 5)
    return pass_
