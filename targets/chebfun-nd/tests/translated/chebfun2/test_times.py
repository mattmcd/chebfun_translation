"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_times.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_times(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    j = 1
    f = chebfun2(ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(x, y))), '@(x,y)cos(x.*y)'))
    h = chebfun2(ml.ml_anon((lambda x, y: ml.ml_mtimes(2, ml.cos(ml.ml_times(x, y)))), '@(x,y)2*cos(x.*y)'))
    k = chebfun2(ml.ml_anon((lambda x, y: ml.ml_power(ml.cos(ml.ml_times(x, y)), 2)), '@(x,y)cos(x.*y).^2'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_times(f, 2), h)), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_mtimes(f, 2), h)), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_mtimes(2, f), h)), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_times(2, f), h)), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_power(f, 2), k)), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_times(f, f), k)), tol), j)
    j = ml.ml_add(j, 1)
    D = ml.ml_vertcat(ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1), ml.ml_horzcat(ml.ml_neg(2), 2, ml.ml_neg(2), 2), ml.ml_horzcat(ml.ml_neg(1), ml.pi, 0, ml.ml_mtimes(2, ml.pi)))
    for r in ml.ml_iter(ml.ml_colon(1, ml.size(D, 1))):
        f = chebfun2(ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(x, y))), '@(x,y)cos(x.*y)'), ml.ml_get(D, r, ml.ML_COLON))
        g = chebfun2(ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_add(x, y), ml.ml_times(x, y))), '@(x,y)x+y+x.*y'), ml.ml_get(D, r, ml.ML_COLON))
        FtimesG = chebfun2(ml.ml_anon((lambda x, y: ml.ml_times(ml.cos(ml.ml_times(x, y)), ml.ml_add(ml.ml_add(x, y), ml.ml_times(x, y)))), '@(x,y)cos(x.*y).*(x+y+x.*y)'), ml.ml_get(D, r, ml.ML_COLON))
        tolr = ml.ml_mtimes(ml.norm(ml.ml_get(D, r, ml.ML_COLON), ml.inf), tol)
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_times(f, g), FtimesG)), ml.ml_mtimes(10, tolr)), j)
        j = ml.ml_add(j, 1)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(x, y))), '@(x,y)cos(x.*y)'))
    g = chebfun2(ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(ml.ml_mtimes(2, x), y))), '@(x,y)cos(2*x.*y)'))
    h = ml.ml_mtimes(f, g)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(h, 0, 0), 2)), tol), j)
    return pass_
