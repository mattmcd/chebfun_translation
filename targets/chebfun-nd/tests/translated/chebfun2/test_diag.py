"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_diag.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_diag(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    j = 1
    f = chebfun2(ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(x, y))), '@(x,y)cos(x.*y)'))
    d1 = chebfun(ml.ml_anon((lambda x: ml.cos(ml.ml_power(x, 2))), '@(x)cos(x.^2)'))
    d2 = chebfun(ml.ml_anon((lambda x: ml.cos(ml.ml_times(x, ml.ml_add(x, 0.1)))), '@(x)cos(x.*(x+.1))'), ml.ml_horzcat(ml.ml_neg(1), 0.9))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.diag(f), d1)), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.diag(f, 0.1), d2)), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sum(ml.diag(f)), ml.trace(f))), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sum(d1), ml.trace(f))), tol), j)
    j = ml.ml_add(j, 1)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(x, y))), '@(x,y)cos(x.*y)'), ml.ml_horzcat(ml.ml_neg(3), 3, ml.ml_neg(1), 4))
    d1 = chebfun(ml.ml_anon((lambda x: ml.cos(ml.ml_power(x, 2))), '@(x)cos(x.^2)'), ml.ml_horzcat(ml.ml_neg(1), 3))
    d2 = chebfun(ml.ml_anon((lambda x: ml.cos(ml.ml_times(x, ml.ml_add(x, 0.1)))), '@(x)cos(x.*(x+.1))'), ml.ml_horzcat(ml.ml_neg(1.1), 3))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.diag(f), d1)), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.diag(f, 0.1), d2)), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sum(ml.diag(f)), ml.trace(f))), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sum(d1), ml.trace(f))), tol), j)
    j = ml.ml_add(j, 1)
    return pass_
