"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spherefunv/test_curl.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')
spherefunv = LazySymbol('chebfun_nd.translated.spherefunv._class', 'spherefunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_curl() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(2e3, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    u = spherefunv()
    f = ml.ml_dispatch('curl', u)
    pass_ = ml.ml_set_cow(pass_, ml.ml_and(ml.isempty(f), ml.isa(f, 'spherefunv')), 1)
    u = ml.ml_getfield(spherefunv, 'unormal')
    f = ml.ml_dispatch('curl', u)
    pass_ = ml.ml_set_cow(pass_, ml.isa(f, 'spherefunv'), 2)
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_mtimes(0, x)), '@(x,y,z)0*x'))
    u = spherefunv(f, f, f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_dispatch('curl', u)), tol), 3)
    f = spherefun(ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'))
    g = spherefun(ml.ml_anon((lambda x, y, z: y), '@(x,y,z)y'))
    h = spherefun(ml.ml_anon((lambda x, y, z: z), '@(x,y,z)z'))
    u = spherefunv(f, g, h)
    curlu = ml.ml_dispatch('curl', u)
    exact = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_mtimes(0, x)), '@(x,y,z)0*x'), ml.ml_anon((lambda x, y, z: ml.ml_mtimes(0, x)), '@(x,y,z)0*x'), ml.ml_anon((lambda x, y, z: ml.ml_mtimes(0, x)), '@(x,y,z)0*x'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(curlu, exact)), tol), 4)
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_mtimes(4, y))), '@(x,y,z)cos(4*y)'))
    g = spherefun(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_mtimes(4, z))), '@(x,y,z)cos(4*z)'))
    h = spherefun(ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_mtimes(4, x))), '@(x,y,z)sin(4*x)'))
    u = spherefunv(f, g, h)
    curlu = ml.ml_dispatch('curl', u)
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_times(ml.ml_times(ml.ml_mtimes(ml.ml_neg(4), x), y), ml.cos(ml.ml_mtimes(4, x))), ml.ml_times(ml.ml_mtimes(4, ml.ml_sub(1, ml.ml_power(z, 2))), ml.sin(ml.ml_mtimes(4, z))))), '@(x,y,z)-4*x.*y.*cos(4*x)+4*(1-z.^2).*sin(4*z)'))
    g = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_sub(ml.ml_times(ml.ml_times(ml.ml_mtimes(4, y), z), ml.sin(ml.ml_mtimes(4, y))), ml.ml_times(ml.ml_mtimes(4, ml.ml_sub(1, ml.ml_power(x, 2))), ml.cos(ml.ml_mtimes(4, x))))), '@(x,y,z)4*y.*z.*sin(4*y)-4*(1-x.^2).*cos(4*x)'))
    h = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_times(ml.ml_times(ml.ml_mtimes(4, x), z), ml.sin(ml.ml_mtimes(4, z))), ml.ml_times(ml.ml_mtimes(4, ml.ml_sub(1, ml.ml_power(y, 2))), ml.sin(ml.ml_mtimes(4, y))))), '@(x,y,z)4*x.*z.*sin(4*z)+4*(1-y.^2).*sin(4*y)'))
    exact = spherefunv(f, g, h)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(curlu, exact)), ml.ml_mtimes(100, tol)), 5)
    return pass_
