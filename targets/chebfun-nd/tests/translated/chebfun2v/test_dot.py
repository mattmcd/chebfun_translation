"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2v/test_dot.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2v = LazySymbol('chebfun_nd.translated.chebfun2v._class', 'chebfun2v')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_dot(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(50, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    F = chebfun2v(ml.ml_anon((lambda x, y: ml.cos(x)), '@(x,y)cos(x)'), ml.ml_anon((lambda x, y: ml.sin(y)), '@(x,y)sin(y)'))
    G = chebfun2v(ml.ml_anon((lambda x, y: x), '@(x,y)x'), ml.ml_anon((lambda x, y: y), '@(x,y)y'))
    dotF1 = ml.dot(F, G)
    dotF2 = ml.ml_mtimes(ml.ml_ctranspose(F), G)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(dotF1, dotF2)), tol), 1)
    F = chebfun2v(ml.ml_anon((lambda x, y: ml.cos(x)), '@(x,y)cos(x)'), ml.ml_anon((lambda x, y: ml.sin(y)), '@(x,y)sin(y)'), ml.ml_anon((lambda x, y: ml.ml_times(x, y)), '@(x,y)x.*y'))
    G = chebfun2v(ml.ml_anon((lambda x, y: x), '@(x,y)x'), ml.ml_anon((lambda x, y: y), '@(x,y)y'), ml.ml_anon((lambda x, y: ml.ml_add(x, y)), '@(x,y)x+y'))
    dotF1 = ml.dot(F, G)
    dotF2 = ml.ml_mtimes(ml.ml_ctranspose(F), G)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(dotF1, dotF2)), tol), 2)
    return pass_
