"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spherefun/test_times.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_times() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)sin(x.*y.*z)'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_times(f, f), ml.ml_power(f, 2)), ml.inf), tol), 1)
    z = spherefun(ml.ml_anon((lambda x, y, z: z), '@(x,y,z)z'))
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_sub(1, ml.ml_power(z, 2))), '@(x,y,z)(1-z.^2)'))
    g = ml.ml_times(z, f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.ml_getfield(g, 'nonZeroPoles'), 0), 2)
    g = ml.ml_times(f, z)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.ml_getfield(g, 'nonZeroPoles'), 0), 3)
    return pass_
