"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfunv/test_diff.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')
diskfunv = LazySymbol('chebfun_nd.translated.diskfunv._class', 'diskfunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_diff() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(1e3, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    j = 1
    u = diskfunv()
    f = ml.ml_dispatch('diffx', u)
    pass_ = ml.ml_set_cow(pass_, ml.ml_and(ml.isempty(f), ml.isa(f, 'diskfunv')), j)
    j = ml.ml_add(j, 1)
    f = ml.ml_dispatch('diffy', u)
    pass_ = ml.ml_set_cow(pass_, ml.ml_and(ml.isempty(f), ml.isa(f, 'diskfunv')), j)
    j = ml.ml_add(j, 1)
    f = ml.diff(u, 2, 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_and(ml.isempty(f), ml.isa(f, 'diskfunv')), j)
    j = ml.ml_add(j, 1)
    f = diskfun(ml.ml_anon((lambda x, y: ml.ml_times(ml.cos(ml.ml_mtimes(3, ml.ml_power(y, 2))), ml.sin(ml.ml_mtimes(2, x)))), '@(x,y)cos(3*y.^2).*sin(2*x)'))
    g = diskfun(ml.ml_anon((lambda x, y: ml.ml_times(ml.sin(ml.ml_power(x, 4)), ml.cos(ml.ml_mtimes(5, y)))), '@(x,y)sin(x.^4).*cos(5*y)'))
    F = diskfunv(f, g)
    G = diskfunv(ml.diff(f, 1, 1), ml.diff(g, 1, 1))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_sub(ml.ml_mtimes(2, ml.ml_dispatch('diffx', F)), ml.diff(F, 1, 1)), G)), tol), j)
    j = ml.ml_add(j, 1)
    G = diskfunv(ml.diff(f, 1, 3), ml.diff(g, 1, 3))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_sub(ml.ml_mtimes(2, ml.ml_dispatch('diffx', F, 3)), ml.diff(F, 1, 3)), G)), tol), j)
    j = ml.ml_add(j, 1)
    G = diskfunv(ml.diff(f, 2, 1), ml.diff(g, 2, 1))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_sub(ml.ml_mtimes(2, ml.ml_dispatch('diffy', F)), ml.diff(F, 2, 1)), G)), tol), j)
    j = ml.ml_add(j, 1)
    G = diskfunv(ml.diff(f, 2, 2), ml.diff(g, 2, 2))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_sub(ml.ml_mtimes(2, ml.ml_dispatch('diffy', F, 2)), ml.diff(F, 2, 2)), G)), tol), j)
    j = ml.ml_add(j, 1)
    F = diskfunv(ml.ml_anon((lambda x, y: ml.cos(x)), '@(x,y)cos(x)'), ml.ml_anon((lambda x, y: ml.sin(y)), '@(x,y)sin(y)'))
    exact = diskfunv(ml.ml_anon((lambda x, y: ml.ml_neg(ml.sin(x))), '@(x,y)-sin(x)'), ml.ml_anon((lambda x, y: ml.ml_mtimes(0, x)), '@(x,y)0*x'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('diffx', F), exact)), tol), j)
    j = ml.ml_add(j, 1)
    exact = diskfunv(ml.ml_anon((lambda x, y: ml.ml_mtimes(0, x)), '@(x,y)0*x'), ml.ml_anon((lambda x, y: ml.cos(y)), '@(x,y)cos(y)'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('diffy', F), exact)), tol), j)
    j = ml.ml_add(j, 1)
    f = diskfun(ml.ml_anon((lambda x, y: ml.ml_times(ml.cos(ml.ml_mtimes(3, ml.ml_power(y, 2))), ml.sin(ml.ml_mtimes(2, x)))), '@(x,y)cos(3*y.^2).*sin(2*x)'))
    g = diskfun(ml.ml_anon((lambda x, y: ml.ml_times(ml.sin(ml.ml_mtimes(ml.pi, ml.ml_power(x, 4))), ml.cos(ml.ml_mtimes(5, y)))), '@(x,y)sin(pi*x.^4).*cos(5*y)'))
    F = diskfunv(f, g)
    exact = diskfunv(ml.ml_anon((lambda x, y: ml.ml_times(ml.ml_mtimes(2, ml.cos(ml.ml_mtimes(3, ml.ml_power(y, 2)))), ml.cos(ml.ml_mtimes(2, x)))), '@(x,y)2*cos(3*y.^2).*cos(2*x)'), ml.ml_anon((lambda x, y: ml.ml_times(ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(4, ml.pi), ml.ml_power(x, 3)), ml.cos(ml.ml_mtimes(ml.pi, ml.ml_power(x, 4)))), ml.cos(ml.ml_mtimes(5, y)))), '@(x,y)4*pi*x.^3.*cos(pi*x.^4).*cos(5*y)'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('diffx', F), exact)), tol), j)
    j = ml.ml_add(j, 1)
    exact = diskfunv(ml.ml_anon((lambda x, y: ml.ml_times(ml.ml_times(ml.ml_mtimes(ml.ml_neg(6), y), ml.sin(ml.ml_mtimes(3, ml.ml_power(y, 2)))), ml.sin(ml.ml_mtimes(2, x)))), '@(x,y)-6*y.*sin(3*y.^2).*sin(2*x)'), ml.ml_anon((lambda x, y: ml.ml_times(ml.ml_mtimes(ml.ml_neg(5), ml.sin(ml.ml_mtimes(5, y))), ml.sin(ml.ml_mtimes(ml.pi, ml.ml_power(x, 4))))), '@(x,y)-5*sin(5*y).*sin(pi*x.^4)'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('diffy', F), exact)), tol), j)
    return pass_
