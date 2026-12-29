"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spherefunv/test_cross.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')
spherefunv = LazySymbol('chebfun_nd.translated.spherefunv._class', 'spherefunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_cross() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(1e3, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    f = spherefunv()
    g = spherefunv()
    h = ml.cross(f, g)
    pass_ = ml.ml_set_cow(pass_, ml.isempty(h), 1)
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(ml.ml_times(ml.ml_add(x, 0.1), y), z))), '@(x,y,z)cos((x+.1).*y.*z)'))
    u = ml.ml_dispatch('grad', f)
    h = ml.cross(u, u)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(h), tol), 2)
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(ml.ml_times(ml.ml_add(x, 0.1), y), z))), '@(x,y,z)cos((x+.1).*y.*z)'))
    u = ml.ml_dispatch('grad', f)
    g = spherefun(ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_times(y, z))), '@(x,y,z)sin(y.*z)'))
    v = ml.ml_dispatch('grad', g)
    w = ml.cross(u, v)
    nrml = spherefunv(spherefun(ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x')), spherefun(ml.ml_anon((lambda x, y, z: y), '@(x,y,z)y')), spherefun(ml.ml_anon((lambda x, y, z: z), '@(x,y,z)z')))
    h = ml.cross(nrml, w)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(h), tol), 3)
    return pass_
