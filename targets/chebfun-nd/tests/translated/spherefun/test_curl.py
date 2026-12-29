"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spherefun/test_curl.m via matlab-backends (NumPy)."""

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
    tol = ml.ml_mtimes(1e2, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    u = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(x, y), z)), '@(x,y,z)x.*y.*z'))
    u = ml.ml_dispatch('curl', u)
    pass_ = ml.ml_set_cow(pass_, ml.isa(u, 'spherefunv'), 1)
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_mtimes(0, x)), '@(x,y,z)0*x'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_dispatch('curl', f)), tol), 2)
    u = ml.ml_dispatch('curl', spherefun(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_sub(x, y), z)), '@(x,y,z)(x-y).*z')))
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_times(ml.ml_sub(x, y), y), ml.ml_power(z, 2))), '@(x,y,z)(x-y).*y+z.^2'))
    g = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_times(ml.ml_sub(y, x), x), ml.ml_power(z, 2))), '@(x,y,z)(y-x).*x+z.^2'))
    h = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_neg(ml.ml_add(x, y)), z)), '@(x,y,z)-(x+y).*z'))
    exact = spherefunv(f, g, h)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact)), tol), 3)
    u = ml.ml_dispatch('curl', spherefun(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_mtimes(4, z))), '@(x,y,z)cos(4*z)')))
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_mtimes(ml.ml_neg(4), y), ml.sin(ml.ml_mtimes(4, z)))), '@(x,y,z)-4*y.*sin(4*z)'))
    g = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_mtimes(4, x), ml.sin(ml.ml_mtimes(4, z)))), '@(x,y,z)4*x.*sin(4*z)'))
    h = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_mtimes(0, x)), '@(x,y,z)0*x'))
    exact = spherefunv(f, g, h)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact)), tol), 4)
    u = ml.ml_dispatch('curl', spherefun(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_mtimes(4, x))), '@(x,y,z)cos(4*x)')))
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_mtimes(0, x)), '@(x,y,z)0*x'))
    g = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_mtimes(ml.ml_neg(4), z), ml.sin(ml.ml_mtimes(4, x)))), '@(x,y,z)-4*z.*sin(4*x)'))
    h = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_mtimes(4, y), ml.sin(ml.ml_mtimes(4, x)))), '@(x,y,z)4*y.*sin(4*x)'))
    exact = spherefunv(f, g, h)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact)), ml.ml_mtimes(100, tol)), 5)
    u = ml.ml_dispatch('curl', spherefun(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_mtimes(4, y))), '@(x,y,z)cos(4*y)')))
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_mtimes(4, z), ml.sin(ml.ml_mtimes(4, y)))), '@(x,y,z)4*z.*sin(4*y)'))
    g = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_mtimes(0, x)), '@(x,y,z)0*x'))
    h = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_mtimes(ml.ml_neg(4), x), ml.sin(ml.ml_mtimes(4, y)))), '@(x,y,z)-4*x.*sin(4*y)'))
    exact = spherefunv(f, g, h)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact)), ml.ml_mtimes(100, tol)), 6)
    return pass_
