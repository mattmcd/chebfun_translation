"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_min.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_min(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    tol = ml.sqrt(tol)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(x, y))), '@(x,y)cos(x.*y)'))
    g = chebfun(ml.ml_anon((lambda x: ml.cos(x)), '@(x)cos(x)'))
    h1 = ml.min(f)
    h2 = ml.min(f, ml.ml_empty())
    h3 = ml.min(f, ml.ml_empty(), 2)
    h4 = ml.min(f, ml.ml_empty(), 3)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h1, ml.ml_transpose(g))), tol), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h2, ml.ml_transpose(g))), tol), 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h3, g)), tol), 3)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h4, f)), tol), 4)
    f = chebfun2(ml.ml_anon((lambda x, y: x), '@(x,y)x'), ml.ml_horzcat(ml.ml_neg(2), 3, ml.ml_neg(4), 10))
    h1 = ml.min(f)
    h2 = ml.min(f, ml.ml_empty())
    h3 = ml.min(f, ml.ml_empty(), 2)
    h4 = ml.min(f, ml.ml_empty(), 3)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h1, ml.ml_transpose(chebfun(ml.ml_anon((lambda x: x), '@(x)x'), ml.ml_horzcat(ml.ml_neg(2), 3))))), tol), 5)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h2, ml.ml_transpose(chebfun(ml.ml_anon((lambda x: x), '@(x)x'), ml.ml_horzcat(ml.ml_neg(2), 3))))), tol), 6)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h3, chebfun(ml.ml_anon((lambda x: ml.ml_add(ml.ml_neg(2), ml.ml_mtimes(0, x))), '@(x)-2+0*x'), ml.ml_horzcat(ml.ml_neg(4), 10)))), ml.ml_mtimes(10, tol)), 7)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h4, f)), tol), 8)
    return pass_
