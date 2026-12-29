"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfunv/test_dot.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2v = LazySymbol('chebfun_nd.translated.chebfun2v._class', 'chebfun2v')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')
diskfunv = LazySymbol('chebfun_nd.translated.diskfunv._class', 'diskfunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_dot() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(10, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    f = diskfunv()
    g = diskfunv()
    h = ml.dot(f, g)
    pass_ = ml.ml_set_cow(pass_, ml.isempty(h), 1)
    F = chebfun2v(ml.ml_anon((lambda x, y: ml.cos(x)), '@(x,y)cos(x)'), ml.ml_anon((lambda x, y: ml.sin(y)), '@(x,y)sin(y)'))
    G = chebfun2v(ml.ml_anon((lambda x, y: x), '@(x,y)x'), ml.ml_anon((lambda x, y: y), '@(x,y)y'))
    dotF1 = ml.dot(F, G)
    dotF2 = ml.ml_mtimes(ml.ml_ctranspose(F), G)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(dotF1, dotF2)), tol), 2)
    u1 = diskfun(ml.ml_anon((lambda x, y: ml.ml_times(x, ml.cos(ml.ml_mtimes(2, y)))), '@(x,y)x.*cos(2*y)'))
    u2 = diskfun(ml.ml_anon((lambda x, y: ml.ml_times(y, ml.sin(ml.ml_mtimes(2, x)))), '@(x,y)y.*sin(2*x)'))
    u = diskfunv(u1, u2)
    v1 = diskfun(ml.ml_anon((lambda x, y: ml.ml_times(x, y)), '@(x,y)x.*y'))
    v2 = diskfun(ml.ml_anon((lambda x, y: ml.ml_power(y, 2)), '@(x,y)y.^2'))
    v = diskfunv(v1, v2)
    f = ml.dot(u, v)
    g = ml.ml_add(ml.ml_times(u1, v1), ml.ml_times(u2, v2))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, f)), tol), 3)
    g = ml.ml_mtimes(ml.ml_ctranspose(u), v)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, f)), tol), 4)
    return pass_
