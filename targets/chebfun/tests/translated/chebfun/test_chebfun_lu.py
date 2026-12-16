"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_chebfun_lu.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_chebfun_lu(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_getfield(pref, 'chebfuneps')
    j = 1
    x = chebfun((lambda x: x))
    A = ml.ml_horzcat(1, x, ml.ml_power(x, 2), ml.ml_power(x, 3), ml.ml_power(x, 4), ml.ml_power(x, 5))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.lu, A)
    L = _out_0
    U = _out_1
    p = _out_2
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.triu(U), U)), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(A, ml.ml_mtimes(L, U))), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.diag(ml.ml_get(L, p, ml.ML_COLON)), ml.ones(ml.size(L, 2), 1))), ml.ml_mtimes(10, tol)), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.tril(ml.ml_get(L, p, ml.ML_COLON)), ml.ml_get(L, p, ml.ML_COLON))), ml.ml_mtimes(10, tol)), j)
    j = ml.ml_add(j, 1)
    x = chebfun((lambda x: x), ml.ml_horzcat(ml.ml_neg(2), 3))
    A = ml.ml_horzcat(1, x, ml.ml_power(x, 2), ml.ml_power(x, 3), ml.ml_power(x, 4), ml.ml_power(x, 5))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.lu, A)
    L = _out_0
    U = _out_1
    p = _out_2
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.triu(U), U)), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(A, ml.ml_mtimes(L, U))), ml.ml_mtimes(1e3, tol)), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.diag(ml.ml_get(L, p, ml.ML_COLON)), ml.ones(ml.size(L, 2), 1))), ml.ml_mtimes(10, tol)), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.tril(ml.ml_get(L, p, ml.ML_COLON)), ml.ml_get(L, p, ml.ML_COLON))), ml.ml_mtimes(20, tol)), j)
    j = ml.ml_add(j, 1)
    return pass_
