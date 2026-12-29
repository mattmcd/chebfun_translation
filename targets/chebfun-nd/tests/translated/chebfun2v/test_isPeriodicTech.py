"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2v/test_isPeriodicTech.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfun2v = LazySymbol('chebfun_nd.translated.chebfun2v._class', 'chebfun2v')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_isPeriodicTech(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    f = chebfun2v(ml.ml_anon((lambda x, y: x), '@(x,y)x'), ml.ml_anon((lambda x, y: y), '@(x,y)y'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_not(ml.ml_dispatch('isPeriodicTech', f)), 1)
    f1 = chebfun2(ml.ml_anon((lambda x, y: ml.cos(ml.ml_mtimes(ml.pi, x))), '@(x,y)cos(pi*x)'), ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(ml.pi), ml.pi), 'trig')
    f2 = chebfun2(ml.ml_anon((lambda x, y: ml.sin(y)), '@(x,y)sin(y)'), ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(ml.pi), ml.pi), 'trig')
    f = ml.ml_vertcat(f1, f2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_dispatch('isPeriodicTech', f), 2)
    f = ml.ml_vertcat(f1, f1, f2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_dispatch('isPeriodicTech', f), 3)
    return pass_
