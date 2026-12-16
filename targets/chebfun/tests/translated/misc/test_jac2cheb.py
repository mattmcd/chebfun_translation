"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/misc/test_jac2cheb.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
jac2cheb = LazySymbol('chebfun_target.translated.jac2cheb', 'jac2cheb')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_jac2cheb(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    seedRNG(1234)
    n = 100
    tol = ml.ml_mtimes(ml.ml_mpower(n, 2), ml.eps)
    C = ml.rand(n, 1)
    err = ml.ml_sub(jac2cheb(C, 0.5, 0.5), jac2cheb(C, ml.ml_add(0.5, ml.eps), 0.5))
    err = ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 1)
    err = ml.ml_sub(jac2cheb(C, ml.ml_neg(0.5), ml.ml_neg(0.5)), jac2cheb(C, ml.ml_add(ml.ml_neg(0.5), ml.eps), ml.ml_neg(0.5)))
    err = ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 2)
    C = ml.rand(n)
    err = ml.ml_sub(jac2cheb(C, 0.5, 0.5), jac2cheb(C, ml.ml_add(0.5, ml.eps), 0.5))
    err = ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 3)
    err = ml.ml_sub(jac2cheb(C, ml.ml_neg(0.5), ml.ml_neg(0.5)), jac2cheb(C, ml.ml_add(ml.ml_neg(0.5), ml.eps), ml.ml_neg(0.5)))
    err = ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 4)
    return pass_
