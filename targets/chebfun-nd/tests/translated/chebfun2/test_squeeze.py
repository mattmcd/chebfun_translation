"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_squeeze.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_squeeze(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(10, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    f = chebfun2(ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(x, y))), '@(x,y)cos(x.*y)'))
    g = ml.squeeze(f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g)), ml.ml_mtimes(2, tol)), 1)
    f = ml.squeeze(chebfun2(ml.ml_anon((lambda x, y: ml.cos(x)), '@(x,y)cos(x)')))
    g = chebfun(ml.ml_anon((lambda x: ml.cos(x)), '@(x)cos(x)'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, ml.ml_transpose(g))), ml.ml_mtimes(100, tol)), 2)
    f = ml.squeeze(chebfun2(ml.ml_anon((lambda x, y: ml.cos(y)), '@(x,y)cos(y)'), ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(2), 3)))
    g = chebfun(ml.ml_anon((lambda x: ml.cos(x)), '@(x)cos(x)'), ml.ml_horzcat(ml.ml_neg(2), 3))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g)), tol), 3)
    return pass_
