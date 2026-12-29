"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfun/test_integral2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_integral2() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.integral2(diskfun()), 0), 1)
    f = ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_add(1, x), y)), '@(x,y)1+x+y')
    g = diskfun(f)
    exact_int = ml.pi
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.integral2(g), exact_int)), tol), 2)
    exact_int = ml.ml_add(ml.ml_mrdivide(ml.pi, 4), ml.ml_mtimes(ml.ml_mrdivide(7, 24), ml.sqrt(3)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.integral2(g, ml.ml_mrdivide(ml.ml_neg(ml.pi), 3), ml.ml_mrdivide(ml.pi, 3), 0.5, 1), exact_int)), tol), 3)
    f = ml.ml_anon((lambda x, y: ml.ml_sub(ml.ml_add(ml.ml_mtimes(10, ml.exp(ml.ml_times(ml.ml_neg(x), y))), ml.ml_times(ml.ml_mtimes(12, ml.ml_power(x, 5)), ml.cos(ml.ml_mtimes(2, y)))), ml.ml_rdivide(10, ml.ml_add(1, ml.exp(ml.ml_sub(x, 0.3)))))), '@(x,y)10*exp(-x.*y)+12*x.^5.*cos(2*y)-10./(1+exp(x-.3))')
    g = diskfun(f)
    true_int = 14.16225689953454
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.integral2(g), true_int)), tol), 4)
    return pass_
