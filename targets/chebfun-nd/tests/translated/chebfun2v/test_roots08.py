"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2v/test_roots08.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_roots08(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e3, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    j = 1
    f = chebfun2(ml.ml_anon((lambda x, y: ml.sin(ml.ml_sub(ml.ml_mtimes(10, x), ml.ml_mrdivide(y, 10)))), '@(x,y)sin(10*x-y/10)'))
    g = chebfun2(ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(ml.ml_mtimes(3, x), y))), '@(x,y)cos(3*x.*y)'))
    r1 = ml.roots(ml.ml_vertcat(f, g), 'ms')
    r2 = ml.roots(ml.ml_vertcat(f, g), 'resultant')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sort(ml.ml_get(r1, ml.ML_COLON, 1)), ml.sort(ml.ml_get(r2, ml.ML_COLON, 1)))), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sort(ml.ml_get(r1, ml.ML_COLON, 2)), ml.sort(ml.ml_get(r2, ml.ML_COLON, 2)))), tol), j)
    j = ml.ml_add(j, 1)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.ml_add(ml.sin(ml.ml_sub(ml.ml_mtimes(10, x), ml.ml_mrdivide(y, 10))), y)), '@(x,y)sin(10*x-y/10)+y'))
    g = chebfun2(ml.ml_anon((lambda x, y: ml.ml_sub(ml.cos(ml.ml_sub(ml.ml_mtimes(10, y), ml.ml_mrdivide(x, 10))), x)), '@(x,y)cos(10*y-x/10)-x'))
    r1 = ml.roots(ml.ml_vertcat(f, g), 'ms')
    r2 = ml.roots(ml.ml_vertcat(f, g), 'resultant')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sort(ml.ml_get(r1, ml.ML_COLON, 1)), ml.sort(ml.ml_get(r2, ml.ML_COLON, 1)))), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sort(ml.ml_get(r1, ml.ML_COLON, 2)), ml.sort(ml.ml_get(r2, ml.ML_COLON, 2)))), tol), j)
    j = ml.ml_add(j, 1)
    return pass_
