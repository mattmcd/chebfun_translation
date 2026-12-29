"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfunv/test_jacobian.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')
diskfunv = LazySymbol('chebfun_nd.translated.diskfunv._class', 'diskfunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_jacobian() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(1e2, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    u = diskfunv()
    f = ml.ml_dispatch('jacobian', u)
    pass_ = ml.ml_set_cow(pass_, ml.ml_and(ml.isempty(f), ml.isa(f, 'diskfun')), 1)
    F = diskfunv(ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(ml.ml_mtimes(ml.pi, x), y))), '@(x,y)cos(pi*x.*y)'), ml.ml_anon((lambda x, y: ml.ml_times(ml.sin(ml.ml_mtimes(ml.pi, y)), ml.cos(ml.ml_mtimes(ml.pi, x)))), '@(x,y)sin(pi*y).*cos(pi*x)'))
    Fx = ml.ml_dispatch('diffx', F)
    Fy = ml.ml_dispatch('diffy', F)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('jacobian', F), ml.ml_sub(ml.ml_times(ml.ml_get(Fx, 1), ml.ml_get(Fy, 2)), ml.ml_times(ml.ml_get(Fy, 1), ml.ml_get(Fx, 2))))), tol), 2)
    true = diskfun(ml.ml_anon((lambda x, y: ml.ml_sub(ml.ml_times(ml.ml_times(ml.ml_times(ml.ml_mtimes(ml.ml_neg(ml.ml_mpower(ml.pi, 2)), y), ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, x), y))), ml.cos(ml.ml_mtimes(ml.pi, y))), ml.cos(ml.ml_times(ml.pi, x))), ml.ml_times(ml.ml_times(ml.ml_times(ml.ml_mtimes(ml.ml_mpower(ml.pi, 2), x), ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, x), y))), ml.sin(ml.ml_mtimes(ml.pi, y))), ml.sin(ml.ml_mtimes(ml.pi, x))))), '@(x,y)-pi^2*y.*sin(pi*x.*y).*cos(pi*y).*cos(pi.*x)-pi^2*x.*sin(pi*x.*y).*sin(pi*y).*sin(pi*x)'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('jacobian', F), true)), ml.ml_mtimes(4, tol)), 3)
    return pass_
