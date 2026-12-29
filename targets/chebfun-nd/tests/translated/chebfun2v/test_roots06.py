"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2v/test_roots06.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_roots06(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e3, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    j = 1
    f = chebfun2(ml.ml_anon((lambda x, y: ml.ml_times(ml.ml_sub(y, ml.ml_mtimes(2, x)), ml.ml_add(y, ml.ml_mtimes(0.5, x)))), '@(x,y)(y-2*x).*(y+0.5*x)'))
    g = chebfun2(ml.ml_anon((lambda x, y: ml.ml_times(x, ml.ml_sub(ml.ml_add(ml.ml_power(x, 2), ml.ml_power(y, 2)), 1))), '@(x,y)x.*(x.^2+y.^2-1)'))
    r2 = ml.roots(ml.ml_vertcat(f, g), 'resultant')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_get(f, ml.ml_get(r2, ml.ML_COLON, 1), ml.ml_get(r2, ml.ML_COLON, 2))), tol), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_get(g, ml.ml_get(r2, ml.ML_COLON, 1), ml.ml_get(r2, ml.ML_COLON, 2))), tol), 2)
    if ml.ml_bool(ml.isa(ml.ml_getfield(pref, 'tech'), 'chebtech2')):
        f = chebfun2(ml.ml_anon((lambda x, y: ml.ml_times(ml.ml_sub(y, ml.ml_mtimes(2, x)), ml.ml_add(y, ml.ml_mtimes(0.5, x)))), '@(x,y)(y-2*x).*(y+.5*x)'))
        g = chebfun2(ml.ml_anon((lambda x, y: ml.ml_times(ml.ml_sub(x, 0.0001), ml.ml_sub(ml.ml_add(ml.ml_power(x, 2), ml.ml_power(y, 2)), 1))), '@(x,y)(x-.0001).*(x.^2+y.^2-1)'))
        r1 = ml.roots(ml.ml_vertcat(f, g), 'ms')
        r2 = ml.roots(ml.ml_vertcat(f, g), 'resultant')
        exact = ml.ml_vertcat(ml.ml_horzcat(ml.ml_mrdivide(1, 10000), ml.ml_mrdivide(ml.ml_neg(1), 20000)), ml.ml_horzcat(ml.ml_mrdivide(1, 10000), ml.ml_mrdivide(1, 5000)), ml.ml_horzcat(ml.ml_mrdivide(ml.ml_neg(2), ml.sqrt(5)), ml.ml_mrdivide(1, ml.sqrt(5))), ml.ml_horzcat(ml.ml_mrdivide(ml.ml_neg(1), ml.sqrt(5)), ml.ml_mrdivide(ml.ml_neg(2), ml.sqrt(5))), ml.ml_horzcat(ml.ml_mrdivide(1, ml.sqrt(5)), ml.ml_mrdivide(2, ml.sqrt(5))), ml.ml_horzcat(ml.ml_mrdivide(2, ml.sqrt(5)), ml.ml_mrdivide(ml.ml_neg(1), ml.sqrt(5))))
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sort(ml.ml_get(r1, ml.ML_COLON, 1)), ml.sort(ml.ml_get(exact, ml.ML_COLON, 1)))), ml.ml_mtimes(10, tol)), 3)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sort(ml.ml_get(r1, ml.ML_COLON, 2)), ml.sort(ml.ml_get(exact, ml.ML_COLON, 2)))), ml.ml_mtimes(10, tol)), 4)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sort(ml.ml_get(r2, ml.ML_COLON, 1)), ml.sort(ml.ml_get(exact, ml.ML_COLON, 1)))), ml.ml_mtimes(100, tol)), 5)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sort(ml.ml_get(r2, ml.ML_COLON, 2)), ml.sort(ml.ml_get(exact, ml.ML_COLON, 2)))), ml.ml_mtimes(100, tol)), 6)
    else:
        pass_ = ml.ml_set_cow(pass_, 1, ml.ml_colon(3, 6))
    f = chebfun2(ml.ml_anon((lambda x, y: ml.ml_sub(ml.ml_times(ml.ml_mtimes(25, x), y), 12)), '@(x,y)25*x.*y-12'))
    g = chebfun2(ml.ml_anon((lambda x, y: ml.ml_sub(ml.ml_add(ml.ml_power(x, 2), ml.ml_power(y, 2)), 1)), '@(x,y)x.^2+y.^2-1'))
    r1 = ml.roots(ml.ml_vertcat(f, g), 'ms')
    r2 = ml.roots(ml.ml_vertcat(f, g), 'resultant')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sort(ml.ml_get(r1, ml.ML_COLON, 1)), ml.sort(ml.ml_get(r2, ml.ML_COLON, 1)))), tol), 7)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sort(ml.ml_get(r1, ml.ML_COLON, 2)), ml.sort(ml.ml_get(r2, ml.ML_COLON, 2)))), tol), 8)
    return pass_
