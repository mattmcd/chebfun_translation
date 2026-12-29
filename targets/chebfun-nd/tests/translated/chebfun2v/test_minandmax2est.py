"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2v/test_minandmax2est.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2v = LazySymbol('chebfun_nd.translated.chebfun2v._class', 'chebfun2v')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_minandmax2est(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    j = 1
    f = chebfun2v()
    pass_ = ml.ml_set_cow(pass_, ml.isempty(ml.ml_dispatch('minandmax2est', f)), 1)
    f = chebfun2v(ml.ml_anon((lambda x, y: x), '@(x,y)x'), ml.ml_horzcat(ml.ml_neg(2), ml.ml_neg(1), 3, 6))
    box = ml.ml_dispatch('minandmax2est', f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.length(box), 2), 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(box, ml.ml_horzcat(ml.ml_neg(2), ml.ml_neg(1)))), tol), 3)
    F = chebfun2v(ml.ml_anon((lambda x, y: x), '@(x,y)x'), ml.ml_anon((lambda x, y: y), '@(x,y)y'), ml.ml_horzcat(ml.ml_neg(2), ml.ml_neg(1), 3, 6))
    box = ml.ml_dispatch('minandmax2est', F)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.length(box), 4), 4)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(box, ml.ml_horzcat(ml.ml_neg(2), ml.ml_neg(1), 3, 6))), tol), 5)
    F = chebfun2v(ml.ml_anon((lambda x, y: x), '@(x,y)x'), ml.ml_anon((lambda x, y: y), '@(x,y)y'), ml.ml_anon((lambda x, y: ml.ml_add(x, y)), '@(x,y)x+y'), ml.ml_horzcat(ml.ml_neg(2), ml.ml_neg(1), 3, 6))
    box = ml.ml_dispatch('minandmax2est', F)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.length(box), 6), 6)
    return pass_
