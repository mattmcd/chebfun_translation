"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfun/test_integral.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_integral() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    f = diskfun()
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.integral(f), 0), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.integral(f, chebfun(ml.ml_anon((lambda x: x), '@(x)x'))), 0), 2)
    f = diskfun(ml.ml_anon((lambda x, y: ml.sin(ml.ml_add(ml.ml_power(x, 2), ml.ml_mtimes(3, y)))), '@(x,y)sin(x.^2+3*y)'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.sum(ml.ml_get(f, ml.ML_COLON, 1)), ml.integral(f, 'unitcircle'))), tol), 3)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.integral(diskfun.harmonic(3, 2, 'neumann'), 'unitcircle')), tol), 4)
    z = chebfun(ml.ml_anon((lambda x: ml.ml_mtimes(0.5, ml.exp(ml.ml_mtimes(ml.ml_mtimes(1j, ml.pi), x)))), '@(x).5*exp(1i*pi*x)'))
    g = diskfun(ml.ml_anon((lambda x, y: ml.exp(ml.ml_sub(ml.ml_mtimes(ml.ml_neg(2), ml.ml_power(x, 2)), ml.ml_mtimes(2, ml.ml_power(y, 2))))), '@(x,y)exp(-2*x.^2-2*y.^2)'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_mtimes(0.5, ml.sum(ml.ml_get(g, ml.ML_COLON, 0.5))), ml.integral(g, z))), tol), 5)
    z = chebfun(ml.ml_anon((lambda x: ml.ml_mtimes(x, ml.exp(ml.ml_mrdivide(ml.ml_mtimes(1j, ml.pi), 4)))), '@(x)x*exp(1i*pi/4)'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.sum(ml.ml_get(g, ml.ml_mrdivide(ml.pi, 4), ml.ML_COLON)), ml.integral(g, z))), tol), 6)
    return pass_
