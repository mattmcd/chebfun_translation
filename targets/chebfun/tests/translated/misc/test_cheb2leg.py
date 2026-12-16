"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/misc/test_cheb2leg.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
cheb2leg = LazySymbol('chebfun_target.translated.cheb2leg', 'cheb2leg')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
leg2cheb = LazySymbol('chebfun_target.translated.leg2cheb', 'leg2cheb')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_cheb2leg(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    E = ml.ml_empty()
    c_cheb = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = 5e-12
    N = 20
    c_cheb = ml.ml_ctranspose(ml.ml_vertcat(ml.zeros(N, 1), 1))
    c_leg = cheb2leg(c_cheb)
    err = ml.norm(ml.ml_sub(c_cheb, c_leg), ml.inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 1)
    c_cheb = ml.ml_rdivide(1, ml.ml_power(ml.ml_ctranspose(ml.ml_colon(N, 1, ml.ml_neg(1))), 2))
    c_cheb = ml.ml_set(c_cheb, ml.ml_neg(ml.ml_get(c_cheb, ml.ml_colon(2, ml.ml_end(c_cheb, 0, 1), 2))), ml.ml_colon(2, ml.ml_end(c_cheb, 0, 1), 2))
    c_leg = cheb2leg(c_cheb)
    c_leg2 = 0.011460983274163
    err = ml.ml_mrdivide(ml.abs(ml.ml_sub(ml.ml_get(c_leg, 2), c_leg2)), ml.abs(c_leg2))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 2)
    c_cheb2 = leg2cheb(c_leg)
    err = ml.norm(ml.ml_sub(c_cheb2, c_cheb), ml.inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 3)
    N = 1000
    c_cheb = ml.ml_ctranspose(ml.ml_vertcat(ml.zeros(N, 1), 1))
    c_leg = cheb2leg(c_cheb)
    err = ml.norm(ml.ml_sub(c_cheb, c_leg), ml.inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, ml.ml_mtimes(10, tol)), 4)
    c_cheb = ml.ml_rdivide(1, ml.ml_power(ml.ml_ctranspose(ml.ml_colon(N, 1, ml.ml_neg(1))), 2))
    c_cheb = ml.ml_set(c_cheb, ml.ml_neg(ml.ml_get(c_cheb, ml.ml_colon(2, ml.ml_end(c_cheb, 0, 1), 2))), ml.ml_colon(2, ml.ml_end(c_cheb, 0, 1), 2))
    c_leg = cheb2leg(c_cheb)
    c_leg442 = ml.ml_neg(8.239505429144573e-04)
    err = ml.ml_mrdivide(ml.abs(ml.ml_sub(ml.ml_get(c_leg, 559), c_leg442)), ml.abs(c_leg442))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, ml.ml_mtimes(10, tol)), 5)
    c_cheb2 = leg2cheb(c_leg)
    err = ml.norm(ml.ml_sub(c_cheb2, c_cheb), ml.inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 6)
    seedRNG(0)
    A = ml.rand(3, 10)
    E = A
    B = cheb2leg(A)
    for jj in ml.ml_iter(ml.ml_colon(1, ml.size(A, 2))):
        E = ml.ml_set(E, cheb2leg(ml.ml_get(A, ml.ML_COLON, jj)), ml.ML_COLON, jj)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(B, E)), tol), 7)
    A = ml.rand(514, 10)
    E = A
    B = cheb2leg(A)
    for jj in ml.ml_iter(ml.ml_colon(1, ml.size(A, 2))):
        E = ml.ml_set(E, cheb2leg(ml.ml_get(A, ml.ML_COLON, jj)), ml.ML_COLON, jj)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(B, E)), tol), 8)
    A = ml.rand(10, 2)
    B = cheb2leg(A)
    C = cheb2leg(A, 'norm')
    D = cheb2leg(A, 'normalized')
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_mtimes(ml.diag(ml.ml_rdivide(1, ml.sqrt(ml.ml_add(ml.ml_ctranspose(ml.ml_colon(0, 9)), ml.ml_mrdivide(1, 2))))), B), C)), ml.ml_mtimes(10, tol)), 9)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(C, D)), tol), 10)
    A = ml.rand(1000, 2)
    B = cheb2leg(A)
    C = cheb2leg(A, 'norm')
    D = cheb2leg(A, 'normalized')
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_mtimes(ml.diag(ml.ml_rdivide(1, ml.sqrt(ml.ml_add(ml.ml_ctranspose(ml.ml_colon(0, 999)), ml.ml_mrdivide(1, 2))))), B), C)), tol), 11)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(C, D)), tol), 12)
    return pass_
