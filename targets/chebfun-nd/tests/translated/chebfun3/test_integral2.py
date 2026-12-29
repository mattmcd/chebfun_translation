"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_integral2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2v = LazySymbol('chebfun_nd.translated.chebfun2v._class', 'chebfun2v')
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_integral2(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e7, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    S = chebfun2v(ml.ml_anon((lambda u, v: ml.ml_times(u, ml.cos(v))), '@(u,v)u.*cos(v)'), ml.ml_anon((lambda u, v: ml.ml_times(u, ml.sin(v))), '@(u,v)u.*sin(v)'), ml.ml_anon((lambda u, v: v), '@(u,v)v'), ml.ml_horzcat(0, 4, 0, ml.ml_mtimes(2, ml.pi)))
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.sqrt(ml.ml_add(ml.ml_add(1, ml.ml_power(x, 2)), ml.ml_power(y, 2)))), '@(x,y,z)sqrt(1+x.^2+y.^2)'), ml.ml_horzcat(ml.ml_neg(4), 4, ml.ml_neg(4), 4, 0, ml.ml_mtimes(2, ml.pi)))
    I = ml.integral2(f, S)
    exact = ml.ml_mrdivide(ml.ml_mtimes(152, ml.pi), 3)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(I, exact)), tol), 1)
    return pass_
