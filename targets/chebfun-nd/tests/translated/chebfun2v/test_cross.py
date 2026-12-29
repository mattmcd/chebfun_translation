"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2v/test_cross.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2v = LazySymbol('chebfun_nd.translated.chebfun2v._class', 'chebfun2v')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_cross(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(10, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    F = chebfun2v(ml.ml_anon((lambda x, y: ml.cos(x)), '@(x,y)cos(x)'), ml.ml_anon((lambda x, y: ml.sin(y)), '@(x,y)sin(y)'))
    G = chebfun2v(ml.ml_anon((lambda x, y: x), '@(x,y)x'), ml.ml_anon((lambda x, y: y), '@(x,y)y'))
    crossF = ml.ml_sub(ml.ml_times(ml.ml_get(F, 1), ml.ml_get(G, 2)), ml.ml_times(ml.ml_get(F, 2), ml.ml_get(G, 1)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.cross(F, G), crossF)), tol), 1)
    F = chebfun2v(ml.ml_anon((lambda x, y: ml.cos(x)), '@(x,y)cos(x)'), ml.ml_anon((lambda x, y: ml.sin(y)), '@(x,y)sin(y)'), ml.ml_anon((lambda x, y: ml.ml_times(x, y)), '@(x,y)x.*y'))
    G = chebfun2v(ml.ml_anon((lambda x, y: x), '@(x,y)x'), ml.ml_anon((lambda x, y: y), '@(x,y)y'), ml.ml_anon((lambda x, y: ml.ml_add(x, y)), '@(x,y)x+y'))
    crossF = ml.ml_vertcat(ml.ml_sub(ml.ml_times(ml.ml_get(F, 2), ml.ml_get(G, 3)), ml.ml_times(ml.ml_get(F, 3), ml.ml_get(G, 2))), ml.ml_sub(ml.ml_times(ml.ml_get(F, 3), ml.ml_get(G, 1)), ml.ml_times(ml.ml_get(F, 1), ml.ml_get(G, 3))), ml.ml_sub(ml.ml_times(ml.ml_get(F, 1), ml.ml_get(G, 2)), ml.ml_times(ml.ml_get(F, 2), ml.ml_get(G, 1))))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.cross(F, G), crossF)), tol), 2)
    return pass_
