"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2v/test_integral.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfun2v = LazySymbol('chebfun_nd.translated.chebfun2v._class', 'chebfun2v')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_integral(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    F = chebfun2v(ml.ml_anon((lambda x, y: ml.ml_neg(y)), '@(x,y)-y'), ml.ml_anon((lambda x, y: x), '@(x,y)x'))
    c = chebfun(ml.ml_anon((lambda t: ml.exp(ml.ml_mtimes(1j, t))), '@(t)exp(1i*t)'), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi))
    I = ml.integral(F, c)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(I, ml.ml_mtimes(2, ml.pi))), tol), 1)
    F = chebfun2v(ml.ml_anon((lambda x, y: ml.ml_times(x, y)), '@(x,y)x.*y'), ml.ml_anon((lambda x, y: y), '@(x,y)y'))
    c = chebfun(ml.ml_anon((lambda t: ml.exp(ml.ml_mtimes(1j, t))), '@(t)exp(1i*t)'), ml.ml_horzcat(0, ml.ml_mrdivide(ml.pi, 2)))
    I = ml.integral(F, c)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(I, ml.ml_mrdivide(1, 6))), tol), 2)
    return pass_
