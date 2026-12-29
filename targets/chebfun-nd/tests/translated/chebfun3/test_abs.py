"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_abs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_abs(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.cos(ml.ml_times(ml.ml_times(x, y), z)), 2)), '@(x,y,z)cos(x.*y.*z)+2'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, ml.abs(f))), tol), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, ml.abs(ml.ml_neg(f)))), tol), 2)
    f = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.cos(ml.ml_times(ml.ml_times(x, y), z)), 2)), '@(x,y,z)cos(x.*y.*z)+2'), ml.ml_horzcat(ml.ml_neg(3), 4, ml.ml_neg(1), 1, ml.ml_neg(2), 0))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, ml.abs(f))), tol), 3)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, ml.abs(ml.ml_neg(f)))), tol), 4)
    try:
        f = chebfun3(ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_mtimes(0.9, x), ml.ml_power(y, 2))), '@(x,y,z).9*x+y.^2'))
        g = ml.abs(f)
    except Exception:
        pass_ = ml.ml_set_cow(pass_, 1, 5)
    return pass_
