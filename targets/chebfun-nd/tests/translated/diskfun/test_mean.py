"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfun/test_mean.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_mean() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    g = diskfun()
    pass_ = ml.ml_set_cow(pass_, ml.isempty(ml.mean(g)), 1)
    g = diskfun(ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_mtimes(0, x), 1)), '@(x,y)0*x+1'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.mean(g), 0.5)), tol), 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.mean(g, 2), 1)), tol), 3)
    g = diskfun(ml.ml_anon((lambda t, r: ml.ml_times(ml.ml_power(r, 2), ml.sin(ml.ml_mtimes(2, t)))), '@(t,r)r.^2.*sin(2*t)'), 'polar')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.mean(g), chebfun(ml.ml_anon((lambda t: ml.ml_mtimes(0.25, ml.sin(ml.ml_mtimes(2, t)))), '@(t).25*sin(2*t)'), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi), 'trig'))), tol), 4)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.mean(g, 2)), tol), 5)
    g = diskfun(ml.ml_anon((lambda x, y: ml.exp(ml.ml_sub(ml.ml_mtimes(ml.ml_neg(10), ml.ml_power(x, 2)), ml.ml_mtimes(10, ml.ml_power(y, 2))))), '@(x,y)exp(-10*x.^2-10*y.^2)'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.sum(ml.sum(g)), ml.ml_dispatch('sum2', g))), tol), 6)
    return pass_
