"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_chebpolyval3.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_chebpolyval3() -> Any:
    _nargin = 0
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    seedRNG(0)
    exactVals = ml.rand(4, 4, 4)
    constructorVals = ml.ml_dispatch('chebpolyval3', chebfun3(exactVals))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(exactVals, ml.ML_COLON), ml.ml_get(constructorVals, ml.ML_COLON))), ml.ml_mtimes(10, tol)), 1)
    A = ml.rand(3, 4, 5)
    f = chebfun3(A)
    B = ml.ml_dispatch('chebpolyval3', f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(A, ml.ML_COLON), ml.ml_get(B, ml.ML_COLON))), tol), 2)
    return pass_
