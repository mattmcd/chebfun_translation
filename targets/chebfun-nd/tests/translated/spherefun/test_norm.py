"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spherefun/test_norm.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_norm() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_add(1, ml.ml_mtimes(0, x))), '@(x,y,z)1+0*x'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.sqrt(ml.ml_dispatch('sum2', f)), ml.norm(f))), tol), 1)
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)cos(x.*y.*z)'))
    s = ml.svd(f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.sum(ml.ml_power(s, 2)), ml.ml_power(ml.norm(f), 2))), tol), 2)
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_add(x, y), z)), '@(x,y,z)x+y+z'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.norm(f, ml.inf), ml.sqrt(3))), tol), 3)
    return pass_
