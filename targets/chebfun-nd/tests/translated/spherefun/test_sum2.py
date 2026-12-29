"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spherefun/test_sum2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_sum2() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    f = ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_add(ml.ml_add(1, x), y), z)), '@(x,y,z)1+x+y+z')
    g = spherefun(f)
    exact_int = ml.ml_mtimes(4, ml.pi)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_dispatch('sum2', g), exact_int)), tol), 1)
    f = ml.ml_anon((lambda x, y, z: ml.ml_sub(ml.ml_add(ml.ml_add(ml.ml_mtimes(0.75, ml.exp(ml.ml_sub(ml.ml_sub(ml.ml_mrdivide(ml.ml_neg(ml.ml_power(ml.ml_sub(ml.ml_mtimes(9, x), 2), 2)), 4), ml.ml_mrdivide(ml.ml_power(ml.ml_sub(ml.ml_mtimes(9, y), 2), 2), 4)), ml.ml_mrdivide(ml.ml_power(ml.ml_sub(ml.ml_mtimes(9, z), 2), 2), 4)))), ml.ml_mtimes(0.75, ml.exp(ml.ml_sub(ml.ml_sub(ml.ml_mrdivide(ml.ml_neg(ml.ml_power(ml.ml_add(ml.ml_mtimes(9, x), 1), 2)), 49), ml.ml_mrdivide(ml.ml_add(ml.ml_mtimes(9, y), 1), 10)), ml.ml_mrdivide(ml.ml_add(ml.ml_mtimes(9, z), 1), 10))))), ml.ml_mtimes(0.5, ml.exp(ml.ml_sub(ml.ml_sub(ml.ml_mrdivide(ml.ml_neg(ml.ml_power(ml.ml_sub(ml.ml_mtimes(9, x), 7), 2)), 4), ml.ml_mrdivide(ml.ml_power(ml.ml_sub(ml.ml_mtimes(9, y), 3), 2), 4)), ml.ml_mrdivide(ml.ml_power(ml.ml_sub(ml.ml_mtimes(9, z), 5), 2), 4))))), ml.ml_mtimes(0.2, ml.exp(ml.ml_sub(ml.ml_sub(ml.ml_neg(ml.ml_power(ml.ml_sub(ml.ml_mtimes(9, x), 4), 2)), ml.ml_power(ml.ml_sub(ml.ml_mtimes(9, y), 7), 2)), ml.ml_power(ml.ml_sub(ml.ml_mtimes(9, z), 5), 2)))))), '@(x,y,z)0.75*exp(-(9*x-2).^2/4-(9*y-2).^2/4-(9*z-2).^2/4)+0.75*exp(-(9*x+1).^2/49-(9*y+1)/10-(9*z+1)/10)+0.5*exp(-(9*x-7).^2/4-(9*y-3).^2/4-(9*z-5).^2/4)-0.2*exp(-(9*x-4).^2-(9*y-7).^2-(9*z-5).^2)')
    exact_int = 6.6961822200736179523
    g = spherefun(f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_dispatch('sum2', g), exact_int)), tol), 2)
    return pass_
