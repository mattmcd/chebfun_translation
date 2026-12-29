"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spherefunv/test_dot.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')
spherefunv = LazySymbol('chebfun_nd.translated.spherefunv._class', 'spherefunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_dot() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(10, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    f = spherefunv()
    g = spherefunv()
    h = ml.dot(f, g)
    pass_ = ml.ml_set_cow(pass_, ml.isempty(h), 1)
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(ml.ml_times(ml.ml_add(x, 0.1), y), z))), '@(x,y,z)cos((x+.1).*y.*z)'))
    u = ml.ml_dispatch('grad', f)
    nrml = spherefunv(spherefun(ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x')), spherefun(ml.ml_anon((lambda x, y, z: y), '@(x,y,z)y')), spherefun(ml.ml_anon((lambda x, y, z: z), '@(x,y,z)z')))
    h = ml.dot(u, nrml)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(h, ml.inf), tol), 2)
    u1 = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(x, z), ml.cos(ml.ml_mtimes(2, y)))), '@(x,y,z)x.*z.*cos(2*y)'))
    u2 = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(y, z), ml.sin(ml.ml_mtimes(2, x)))), '@(x,y,z)y.*z.*sin(2*x)'))
    u3 = spherefun(ml.ml_anon((lambda x, y, z: ml.exp(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)exp(x.*y.*z)'))
    u = spherefunv(u1, u2, u3)
    v1 = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_times(x, y)), '@(x,y,z)x.*y'))
    v2 = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_times(y, z)), '@(x,y,z)y.*z'))
    v3 = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_times(z, x)), '@(x,y,z)z.*x'))
    v = spherefunv(v1, v2, v3)
    f = ml.dot(u, v)
    g = ml.ml_add(ml.ml_add(ml.ml_times(u1, v1), ml.ml_times(u2, v2)), ml.ml_times(u3, v3))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, f)), tol), 3)
    g = ml.ml_mtimes(ml.ml_ctranspose(u), v)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, f)), tol), 4)
    return pass_
