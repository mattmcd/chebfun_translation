"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_chol.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_chol(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    j = 1
    x = chebpts(100)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.ml_rdivide(1, ml.ml_add(ml.ml_add(10, ml.ml_power(x, 2)), ml.ml_power(y, 2)))), '@(x,y)1./(10+x.^2+y.^2)'))
    R = ml.chol(f)
    g = ml.ml_mtimes(ml.ml_ctranspose(R), R)
    pivPos = ml.ml_getfield(f, 'pivotLocations')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(pivPos, ml.ML_COLON, 1), ml.ml_get(pivPos, ml.ML_COLON, 2))), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('fevalm', f, x, x), ml.ml_dispatch('fevalm', g, x, x))), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(R, 1, ml.ml_get(pivPos, 1, 2)), ml.sqrt(ml.feval(f, ml.ml_get(pivPos, 1, 1), ml.ml_get(pivPos, 1, 2))))), tol), j)
    j = ml.ml_add(j, 1)
    p = ml.ml_get(pivPos, ml.ML_COLON, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.diag(ml.ml_mtimes(ml.ml_ctranspose(ml.ml_get(R, ml.ML_COLON, p)), ml.ml_get(R, ml.ML_COLON, p))), ml.ml_get(f, p, p))), tol), j)
    j = ml.ml_add(j, 1)
    x = chebpts(100, ml.ml_horzcat(ml.ml_neg(2.1), 4.3))
    f = chebfun2(ml.ml_anon((lambda x, y: ml.ml_rdivide(1, ml.ml_add(ml.ml_add(10, ml.ml_power(x, 2)), ml.ml_power(y, 2)))), '@(x,y)1./(10+x.^2+y.^2)'), ml.ml_horzcat(ml.ml_neg(2.1), 4.3, ml.ml_neg(2.1), 4.3))
    R = ml.chol(f)
    g = ml.ml_mtimes(ml.ml_ctranspose(R), R)
    pivPos = ml.ml_getfield(f, 'pivotLocations')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(pivPos, ml.ML_COLON, 1), ml.ml_get(pivPos, ml.ML_COLON, 2))), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('fevalm', f, x, x), ml.ml_dispatch('fevalm', g, x, x))), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(R, 1, ml.ml_get(pivPos, 1, 2)), ml.sqrt(ml.feval(f, ml.ml_get(pivPos, 1, 1), ml.ml_get(pivPos, 1, 2))))), tol), j)
    j = ml.ml_add(j, 1)
    p = ml.ml_get(pivPos, ml.ML_COLON, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.diag(ml.ml_mtimes(ml.ml_ctranspose(ml.ml_get(R, ml.ML_COLON, p)), ml.ml_get(R, ml.ML_COLON, p))), ml.ml_get(f, p, p))), tol), j)
    j = ml.ml_add(j, 1)
    x = chebfun(ml.ml_anon((lambda x: x), '@(x)x'))
    A = ml.ml_horzcat(ml.ml_power(x, 2), ml.ml_power(x, 4))
    B = ml.ml_mtimes(A, ml.ml_ctranspose(A))
    R = ml.chol(B)
    err = ml.norm(ml.ml_sub(ml.ml_mtimes(ml.ml_transpose(R), R), B), ml.Inf)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(err, tol), j)
    j = ml.ml_add(j, 1)
    return pass_
