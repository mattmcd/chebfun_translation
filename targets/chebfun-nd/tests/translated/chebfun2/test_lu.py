"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_lu.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_lu(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    x = chebpts(100)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(x, y))), '@(x,y)cos(x.*y)'))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.lu, f)
    L = _out_0
    U = _out_1
    g = ml.ml_mtimes(L, U)
    pivPos = ml.ml_getfield(f, 'pivotLocations')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('fevalm', f, x, x), ml.ml_dispatch('fevalm', g, x, x))), tol), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.diag(ml.ml_get(L, ml.ml_get(pivPos, ml.ML_COLON, 2), ml.ML_COLON)), ml.ones(ml.length(f), 1))), tol), 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.tril(ml.ml_get(U, ml.ML_COLON, ml.ml_get(pivPos, ml.ML_COLON, 1)), ml.ml_neg(1))), ml.sqrt(tol)), 3)
    x = chebpts(100, ml.ml_horzcat(ml.ml_neg(2.1), 4.3))
    y = chebpts(100, ml.ml_horzcat(ml.ml_neg(1), 2.7))
    f = chebfun2(ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(x, y))), '@(x,y)cos(x.*y)'), ml.ml_horzcat(ml.ml_neg(2.1), 4.3, ml.ml_neg(1), 2.7))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.lu, f)
    L = _out_0
    U = _out_1
    g = ml.ml_mtimes(L, U)
    pivPos = ml.ml_getfield(f, 'pivotLocations')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('fevalm', f, x, y), ml.ml_dispatch('fevalm', g, x, y))), ml.ml_mtimes(2, tol)), 4)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.diag(ml.ml_get(L, ml.ml_get(pivPos, ml.ML_COLON, 2), ml.ML_COLON)), ml.ones(ml.length(f), 1))), tol), 5)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.tril(ml.ml_get(U, ml.ML_COLON, ml.ml_get(pivPos, ml.ML_COLON, 1)), ml.ml_neg(1))), ml.sqrt(tol)), 6)
    return pass_
