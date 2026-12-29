"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spherefunv/test_div.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')
spherefunv = LazySymbol('chebfun_nd.translated.spherefunv._class', 'spherefunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_div() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(1e2, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    u = spherefunv()
    f = ml.ml_dispatch('div', u)
    pass_ = ml.ml_set_cow(pass_, ml.ml_and(ml.isempty(f), ml.isa(f, 'spherefun')), 1)
    u = ml.ml_getfield(spherefunv, 'unormal')
    f = ml.ml_dispatch('div', u)
    pass_ = ml.ml_set_cow(pass_, ml.isa(f, 'spherefun'), 2)
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_mtimes(0, x)), '@(x,y,z)0*x'))
    u = spherefunv(f, f, f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_dispatch('div', u), ml.inf), tol), 3)
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_add(1, ml.ml_times(ml.ml_mtimes(2, x), ml.ml_sub(y, x))), z)), '@(x,y,z)(1+2*x.*(y-x)).*z'))
    g = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_add(ml.ml_neg(1), ml.ml_times(ml.ml_mtimes(2, y), ml.ml_sub(y, x))), z)), '@(x,y,z)(-1+2*y.*(y-x)).*z'))
    h = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_neg(ml.ml_sub(x, y)), ml.ml_sub(ml.ml_mtimes(2, ml.ml_power(z, 2)), 1))), '@(x,y,z)-(x-y).*(2*z.^2-1)'))
    u = spherefunv(f, g, h)
    divu = ml.ml_dispatch('div', u)
    exact = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_mtimes(ml.ml_neg(6), ml.ml_sub(x, y)), z)), '@(x,y,z)-6*(x-y).*z'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(divu, exact), ml.inf), tol), 4)
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(ml.ml_mtimes(4, x), z), ml.sin(ml.ml_mtimes(4, z)))), '@(x,y,z)4*x.*z.*sin(4*z)'))
    g = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(ml.ml_mtimes(4, y), z), ml.sin(ml.ml_mtimes(4, z)))), '@(x,y,z)4*y.*z.*sin(4*z)'))
    h = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_mtimes(ml.ml_neg(4), ml.ml_sub(1, ml.ml_power(z, 2))), ml.sin(ml.ml_mtimes(4, z)))), '@(x,y,z)-4*(1-z.^2).*sin(4*z)'))
    u = spherefunv(f, g, h)
    divu = ml.ml_dispatch('div', u)
    exact = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_mtimes(ml.ml_neg(8), ml.ml_sub(ml.ml_times(ml.ml_mtimes(2, ml.ml_sub(1, ml.ml_power(z, 2))), ml.cos(ml.ml_mtimes(4, z))), ml.ml_times(z, ml.sin(ml.ml_mtimes(4, z)))))), '@(x,y,z)-8*(2*(1-z.^2).*cos(4*z)-z.*sin(4*z))'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(divu, exact), ml.inf), ml.ml_mtimes(100, tol)), 5)
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_mtimes(4, ml.ml_sub(ml.ml_power(x, 2), 1)), ml.sin(ml.ml_mtimes(4, x)))), '@(x,y,z)4*(x.^2-1).*sin(4*x)'))
    g = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(ml.ml_mtimes(4, x), y), ml.sin(ml.ml_mtimes(4, x)))), '@(x,y,z)4*x.*y.*sin(4*x)'))
    h = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(ml.ml_mtimes(4, x), z), ml.sin(ml.ml_mtimes(4, x)))), '@(x,y,z)4*x.*z.*sin(4*x)'))
    u = spherefunv(f, g, h)
    divu = ml.ml_dispatch('div', u)
    exact = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_mtimes(ml.ml_neg(8), ml.ml_sub(ml.ml_times(ml.ml_mtimes(2, ml.ml_sub(1, ml.ml_power(x, 2))), ml.cos(ml.ml_mtimes(4, x))), ml.ml_times(x, ml.sin(ml.ml_mtimes(4, x)))))), '@(x,y,z)-8*(2*(1-x.^2).*cos(4*x)-x.*sin(4*x))'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(divu, exact), ml.inf), ml.ml_mtimes(200, tol)), 6)
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(ml.ml_mtimes(4, x), y), ml.sin(ml.ml_mtimes(4, y)))), '@(x,y,z)4*x.*y.*sin(4*y)'))
    g = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_mtimes(4, ml.ml_sub(ml.ml_power(y, 2), 1)), ml.sin(ml.ml_mtimes(4, y)))), '@(x,y,z)4*(y.^2-1).*sin(4*y)'))
    h = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(ml.ml_mtimes(4, y), z), ml.sin(ml.ml_mtimes(4, y)))), '@(x,y,z)4*y.*z.*sin(4*y)'))
    u = spherefunv(f, g, h)
    divu = ml.ml_dispatch('div', u)
    exact = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_mtimes(ml.ml_neg(8), ml.ml_sub(ml.ml_times(ml.ml_mtimes(2, ml.ml_sub(1, ml.ml_power(y, 2))), ml.cos(ml.ml_mtimes(4, y))), ml.ml_times(y, ml.sin(ml.ml_mtimes(4, y)))))), '@(x,y,z)-8*(2*(1-y.^2).*cos(4*y)-y.*sin(4*y))'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(divu, exact), ml.inf), ml.ml_mtimes(200, tol)), 7)
    divergenceu = ml.ml_dispatch('divergence', u)
    pass_ = ml.ml_set_cow(pass_, ml.isequal(divu, divergenceu), 8)
    return pass_
