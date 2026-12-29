"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_integral.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_integral(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e3, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_times(ml.ml_mtimes(2, x), y), ml.ml_mtimes(3, z))), '@(x,y,z)2*x.*y+3*z'))
    curve = chebfun(ml.ml_anon((lambda t: ml.ml_horzcat(ml.ml_mtimes(2, t), ml.ml_mtimes(5, t), ml.ml_mtimes(4, t))), '@(t)[2*t 5*t 4*t]'), ml.ml_horzcat(0, 1))
    exact = ml.ml_mtimes(38, ml.sqrt(5))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.ml_mrdivide(ml.abs(ml.ml_sub(ml.integral(f, curve), exact)), exact), tol), 1)
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_power(x, 2), z)), '@(x,y,z)x.^2.*z'))
    curve = chebfun(ml.ml_anon((lambda t: ml.ml_horzcat(ml.ml_neg(t), ml.ml_add(6, ml.ml_mtimes(2, t)), ml.ml_add(2, ml.ml_mtimes(5, t)))), '@(t)[-t 6+2*t 2+5*t]'), ml.ml_horzcat(0, 1))
    exact = ml.ml_mrdivide(ml.ml_mtimes(23, ml.sqrt(30)), 12)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.ml_mrdivide(ml.abs(ml.ml_sub(ml.integral(f, curve), exact)), exact), tol), 2)
    dom = ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1, 0, ml.ml_mtimes(12, ml.pi))
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(x, y), z)), '@(x,y,z)x.*y.*z'), dom)
    curve = chebfun(ml.ml_anon((lambda t: ml.ml_horzcat(ml.cos(t), ml.sin(t), ml.ml_mtimes(3, t))), '@(t)[cos(t)sin(t)3*t]'), ml.ml_horzcat(0, ml.ml_mtimes(4, ml.pi)))
    exact = ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(3), ml.sqrt(10)), ml.pi)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.ml_mrdivide(ml.abs(ml.ml_sub(ml.integral(f, curve), exact)), exact), tol), 3)
    return pass_
