"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spherefunv/test_tangentnormal.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')
spherefunv = LazySymbol('chebfun_nd.translated.spherefunv._class', 'spherefunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_tangentnormal() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(1e2, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    f = spherefun(ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'))
    g = spherefun(ml.ml_anon((lambda x, y, z: y), '@(x,y,z)y'))
    h = spherefun(ml.ml_anon((lambda x, y, z: z), '@(x,y,z)z'))
    u = spherefunv(f, g, h)
    nu = ml.ml_dispatch('normal', u)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, nu)), tol), 1)
    tu = ml.ml_dispatch('tangent', u)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(tu), tol), 2)
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x), y), z))), '@(x,y,z)cos(2*pi*x.*y.*z)'))
    u = ml.ml_dispatch('grad', f)
    tu = ml.ml_dispatch('tangent', u)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, tu)), tol), 3)
    nu = ml.ml_dispatch('normal', u)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(nu), tol), 4)
    f = spherefun(ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'))
    g = spherefun(ml.ml_anon((lambda x, y, z: y), '@(x,y,z)y'))
    h = spherefun(ml.ml_anon((lambda x, y, z: z), '@(x,y,z)z'))
    u = spherefunv(f, g, h)
    un = spherefunv.unormal()
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, un)), tol), 5)
    return pass_
