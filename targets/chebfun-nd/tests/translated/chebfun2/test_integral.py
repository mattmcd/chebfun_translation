"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_integral.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_integral(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    c = chebfun(ml.ml_anon((lambda t: ml.exp(ml.ml_mtimes(1j, t))), '@(t)exp(1i*t)'), ml.ml_horzcat(0, ml.ml_mtimes(2, ml.pi)))
    f = chebfun2(ml.ml_anon((lambda x, y: ml.ml_add(1, ml.ml_mtimes(0, x))), '@(x,y)1+0*x'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.integral(f, c), ml.ml_mtimes(2, ml.pi))), tol), 1)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.cos(x)), '@(x,y)cos(x)'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.integral(f, c), ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), ml.besselj(0, 1)))), tol), 2)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(x, y))), '@(x,y)cos(x.*y)'))
    exact = ml.sum(chebfun(ml.ml_anon((lambda t: ml.cos(ml.ml_times(ml.cos(t), ml.sin(t)))), '@(t)cos(cos(t).*sin(t))'), ml.ml_horzcat(0, ml.ml_mtimes(2, ml.pi))))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.integral(f, c), exact)), tol), 3)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.ml_add(ml.cos(x), ml.sin(y))), '@(x,y)cos(x)+sin(y)'))
    c = chebfun(ml.ml_anon((lambda t: t), '@(t)t'))
    exact = ml.sum(chebfun(ml.ml_anon((lambda t: ml.cos(t)), '@(t)cos(t)')))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.integral(f, c), exact)), tol), 4)
    return pass_
