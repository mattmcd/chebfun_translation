"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfunv/test_cross.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')
diskfunv = LazySymbol('chebfun_nd.translated.diskfunv._class', 'diskfunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_cross() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(1e3, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    f = diskfunv()
    g = diskfunv()
    h = ml.cross(f, g)
    pass_ = ml.ml_set_cow(pass_, ml.isempty(h), 1)
    F = diskfunv(ml.ml_anon((lambda x, y: ml.cos(x)), '@(x,y)cos(x)'), ml.ml_anon((lambda x, y: ml.sin(y)), '@(x,y)sin(y)'))
    G = diskfunv(ml.ml_anon((lambda x, y: x), '@(x,y)x'), ml.ml_anon((lambda x, y: y), '@(x,y)y'))
    crossF = ml.ml_sub(ml.ml_times(ml.ml_get(F, 1), ml.ml_get(G, 2)), ml.ml_times(ml.ml_get(F, 2), ml.ml_get(G, 1)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.cross(F, G), crossF)), tol), 2)
    f = diskfun(ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(ml.ml_add(x, 0.1), y))), '@(x,y)cos((x+.1).*y)'))
    u = ml.ml_dispatch('grad', f)
    h = ml.cross(u, u)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(h), tol), 3)
    return pass_
