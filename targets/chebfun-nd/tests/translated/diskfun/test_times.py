"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfun/test_times.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_times() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    f = diskfun(ml.ml_anon((lambda x, y: ml.sin(ml.ml_times(x, y))), '@(x,y)sin(x.*y)'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_times(f, f), ml.ml_power(f, 2)), ml.inf), tol), 1)
    z = diskfun(ml.ml_anon((lambda x, y: ml.cos(x)), '@(x,y)cos(x)'))
    f = diskfun(ml.ml_anon((lambda x, y: ml.sin(y)), '@(x,y)sin(y)'))
    g = ml.ml_times(z, f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.ml_getfield(g, 'nonZeroPoles'), 0), 2)
    g = ml.ml_times(f, z)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.ml_getfield(g, 'nonZeroPoles'), 0), 3)
    return pass_
