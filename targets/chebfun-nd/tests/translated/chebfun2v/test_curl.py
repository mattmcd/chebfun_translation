"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2v/test_curl.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfun2v = LazySymbol('chebfun_nd.translated.chebfun2v._class', 'chebfun2v')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_curl(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(50, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    F = chebfun2v(ml.ml_anon((lambda x, y: ml.cos(x)), '@(x,y)cos(x)'), ml.ml_anon((lambda x, y: ml.sin(y)), '@(x,y)sin(y)'))
    curlF = ml.ml_sub(ml.diff(ml.ml_get(F, 2), 1, 2), ml.diff(ml.ml_get(F, 1), 1, 1))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(curlF, ml.ml_dispatch('curl', F))), tol), 1)
    F = chebfun2v(ml.ml_anon((lambda x, y: ml.cos(x)), '@(x,y)cos(x)'), ml.ml_anon((lambda x, y: ml.sin(y)), '@(x,y)sin(y)'), ml.ml_anon((lambda x, y: ml.ml_times(x, y)), '@(x,y)x.*y'))
    curlF = ml.ml_vertcat(ml.diff(ml.ml_get(F, 3), 1, 1), ml.ml_neg(ml.diff(ml.ml_get(F, 3), 1, 2)), ml.ml_sub(ml.diff(ml.ml_get(F, 2), 1, 2), ml.diff(ml.ml_get(F, 1), 1, 1)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(curlF, ml.ml_dispatch('curl', F))), tol), 2)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_add(ml.cos(ml.ml_add(x, ml.ml_power(y, 2))), ml.sin(y)), y)), '@(x,y)cos(x+y.^2)+sin(y)+y'))
    F = ml.ml_dispatch('gradient', f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_dispatch('curl', F)), tol), 3)
    return pass_
