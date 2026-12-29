"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfun/test_power.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_power() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    f = diskfun(ml.ml_anon((lambda x, y: x), '@(x,y)x'))
    g = diskfun(ml.ml_anon((lambda x, y: ml.ml_power(x, 2)), '@(x,y)x.^2'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_power(ml.ml_dispatch('sample', f, 100, 100), 2), ml.ml_dispatch('sample', g, 100, 100)), ml.inf), tol), 1)
    f = diskfun(ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(x, y))), '@(x,y)cos(x.*y)'))
    g = diskfun(ml.ml_anon((lambda x, y: ml.ml_power(ml.cos(ml.ml_times(x, y)), ml.cos(ml.ml_times(x, y)))), '@(x,y)cos(x.*y).^cos(x.*y)'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('sample', ml.ml_power(f, f), 100, 100), ml.ml_dispatch('sample', g, 100, 100))), tol), 2)
    return pass_
