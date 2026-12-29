"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spherefun/test_grad.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')
spherefunv = LazySymbol('chebfun_nd.translated.spherefunv._class', 'spherefunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_grad() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(1e2, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    u = spherefun()
    f = ml.ml_dispatch('grad', u)
    pass_ = ml.ml_set_cow(pass_, ml.ml_and(ml.isempty(f), ml.isa(f, 'spherefunv')), 1)
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_mtimes(0, x)), '@(x,y,z)0*x'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_dispatch('grad', f)), tol), 2)
    u = ml.ml_dispatch('grad', spherefun(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_sub(x, y), z)), '@(x,y,z)(x-y).*z')))
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_add(1, ml.ml_times(ml.ml_mtimes(2, x), ml.ml_sub(y, x))), z)), '@(x,y,z)(1+2*x.*(y-x)).*z'))
    g = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_add(ml.ml_neg(1), ml.ml_times(ml.ml_mtimes(2, y), ml.ml_sub(y, x))), z)), '@(x,y,z)(-1+2*y.*(y-x)).*z'))
    h = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_neg(ml.ml_sub(x, y)), ml.ml_sub(ml.ml_mtimes(2, ml.ml_power(z, 2)), 1))), '@(x,y,z)-(x-y).*(2*z.^2-1)'))
    exact = spherefunv(f, g, h)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact)), tol), 3)
    u = ml.ml_dispatch('grad', spherefun(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_mtimes(4, z))), '@(x,y,z)cos(4*z)')))
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(ml.ml_mtimes(4, x), z), ml.sin(ml.ml_mtimes(4, z)))), '@(x,y,z)4*x.*z.*sin(4*z)'))
    g = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(ml.ml_mtimes(4, y), z), ml.sin(ml.ml_mtimes(4, z)))), '@(x,y,z)4*y.*z.*sin(4*z)'))
    h = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_mtimes(ml.ml_neg(4), ml.ml_sub(1, ml.ml_power(z, 2))), ml.sin(ml.ml_mtimes(4, z)))), '@(x,y,z)-4*(1-z.^2).*sin(4*z)'))
    exact = spherefunv(f, g, h)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact)), tol), 4)
    u = ml.ml_dispatch('grad', spherefun(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_mtimes(4, x))), '@(x,y,z)cos(4*x)')))
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_mtimes(4, ml.ml_sub(ml.ml_power(x, 2), 1)), ml.sin(ml.ml_mtimes(4, x)))), '@(x,y,z)4*(x.^2-1).*sin(4*x)'))
    g = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(ml.ml_mtimes(4, x), y), ml.sin(ml.ml_mtimes(4, x)))), '@(x,y,z)4*x.*y.*sin(4*x)'))
    h = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(ml.ml_mtimes(4, x), z), ml.sin(ml.ml_mtimes(4, x)))), '@(x,y,z)4*x.*z.*sin(4*x)'))
    exact = spherefunv(f, g, h)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact)), ml.ml_mtimes(20, tol)), 5)
    u = ml.ml_dispatch('grad', spherefun(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_mtimes(4, y))), '@(x,y,z)cos(4*y)')))
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(ml.ml_mtimes(4, x), y), ml.sin(ml.ml_mtimes(4, y)))), '@(x,y,z)4*x.*y.*sin(4*y)'))
    g = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_mtimes(4, ml.ml_sub(ml.ml_power(y, 2), 1)), ml.sin(ml.ml_mtimes(4, y)))), '@(x,y,z)4*(y.^2-1).*sin(4*y)'))
    h = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(ml.ml_mtimes(4, y), z), ml.sin(ml.ml_mtimes(4, y)))), '@(x,y,z)4*y.*z.*sin(4*y)'))
    exact = spherefunv(f, g, h)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact)), ml.ml_mtimes(10, tol)), 6)
    gradientu = ml.ml_dispatch('gradient', spherefun(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_mtimes(4, y))), '@(x,y,z)cos(4*y)')))
    pass_ = ml.ml_set_cow(pass_, ml.isequal(u, gradientu), 7)
    return pass_
