"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_sum.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_sum(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    j = 1
    f = 'x.^2 + 4*y'
    f = chebfun2(f, ml.ml_horzcat(11, 14, 7, 10))
    exact = 1719
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.integral2(f), exact)), ml.ml_mtimes(30, tol)), j)
    j = ml.ml_add(j, 1)
    f = chebfun2(ml.ml_anon((lambda x, y: x), '@(x,y)x'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sum(f), ml.ml_ctranspose(chebfun(ml.ml_anon((lambda x: ml.ml_mtimes(2, x)), '@(x)2*x'))))), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sum(f, 1), ml.sum(f))), ml.ml_mtimes(10, ml.eps)), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.sum(f, 2)), ml.ml_mtimes(10, ml.eps)), j)
    j = ml.ml_add(j, 1)
    f = chebfun2(ml.ml_anon((lambda x, y: y), '@(x,y)y'), ml.ml_horzcat(0, 1, ml.ml_neg(ml.pi), ml.pi))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.sum(f)), ml.ml_mtimes(10, ml.eps)), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sum(f, 1), ml.sum(f))), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sum(f, 2), chebfun(ml.ml_anon((lambda x: x), '@(x)x'), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi)))), tol), j)
    j = ml.ml_add(j, 1)
    return pass_
