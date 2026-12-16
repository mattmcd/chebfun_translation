"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/misc/test_leg2cheb.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
cheb2leg = LazySymbol('chebfun_target.translated.cheb2leg', 'cheb2leg')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
leg2cheb = LazySymbol('chebfun_target.translated.leg2cheb', 'leg2cheb')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_leg2cheb(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    A = ml.ml_empty()
    E = ml.ml_empty()
    c_leg = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = 1e-13
    N = 20
    c_leg = ml.ml_ctranspose(ml.ml_vertcat(ml.zeros(N, 1), 1))
    c_cheb = leg2cheb(c_leg)
    err = ml.norm(ml.ml_sub(c_leg, c_cheb), ml.inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 1)
    c_leg = ml.ml_rdivide(1, ml.ml_power(ml.ml_ctranspose(ml.ml_colon(N, 1, ml.ml_neg(1))), 2))
    c_leg = ml.ml_set(c_leg, ml.ml_neg(ml.ml_get(c_leg, ml.ml_colon(2, ml.ml_end(c_leg, 0, 1), 2))), ml.ml_colon(2, ml.ml_end(c_leg, 0, 1), 2))
    c_cheb = leg2cheb(c_leg)
    c_cheb2 = ml.ml_neg(0.087275909551917)
    err = ml.ml_mrdivide(ml.abs(ml.ml_sub(ml.ml_get(c_cheb, 2), c_cheb2)), ml.abs(c_cheb2))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 2)
    c_leg2 = cheb2leg(c_cheb)
    err = ml.norm(ml.ml_sub(c_leg2, c_leg), ml.inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 3)
    N = 1000
    c_leg = ml.ml_ctranspose(ml.ml_vertcat(ml.zeros(N, 1), 1))
    c_cheb = leg2cheb(c_leg)
    err = ml.norm(ml.ml_sub(c_leg, c_cheb), ml.inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, ml.ml_mtimes(10, tol)), 4)
    c_leg = ml.ml_rdivide(1, ml.ml_power(ml.ml_ctranspose(ml.ml_colon(N, 1, ml.ml_neg(1))), 2))
    c_leg = ml.ml_set(c_leg, ml.ml_neg(ml.ml_get(c_leg, ml.ml_colon(2, ml.ml_end(c_leg, 0, 1), 2))), ml.ml_colon(2, ml.ml_end(c_leg, 0, 1), 2))
    c_cheb = leg2cheb(c_leg)
    c_cheb559 = 6.37950860067600201345500683285806679e-04
    err = ml.ml_mrdivide(ml.abs(ml.ml_sub(ml.ml_get(c_cheb, 559), c_cheb559)), ml.abs(c_cheb559))
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, ml.ml_mtimes(10, tol)), 5)
    c_leg2 = cheb2leg(c_cheb)
    err = ml.norm(ml.ml_sub(c_leg2, c_leg), ml.inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, ml.ml_mtimes(10, tol)), 6)
    A = ml.rand(3, 10)
    E = A
    B = leg2cheb(A)
    for jj in ml.ml_iter(ml.ml_colon(1, ml.size(A, 2))):
        E = ml.ml_set(E, leg2cheb(ml.ml_get(A, ml.ML_COLON, jj)), ml.ML_COLON, jj)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(B, E)), tol), 7)
    A = ml.rand(514, 10)
    E = A
    B = leg2cheb(A)
    for jj in ml.ml_iter(ml.ml_colon(1, ml.size(A, 2))):
        E = ml.ml_set(E, leg2cheb(ml.ml_get(A, ml.ML_COLON, jj)), ml.ML_COLON, jj)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(B, E)), tol), 8)
    A = ml.zeros(10, 1)
    A = ml.ml_set(A, 1, 1)
    B = leg2cheb(A, 'norm')
    f = chebfun(B, 'coeffs')
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_sub(ml.norm(f), 1), tol), 9)
    A = ml.zeros(1000, 1)
    A = ml.ml_set(A, 1, 1)
    B = leg2cheb(A, 'normalize')
    f = chebfun(B, 'coeffs')
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_sub(ml.norm(f), 1), tol), 10)
    A = ml.zeros(10, 1)
    A = ml.ml_set(A, 1, 1)
    B = leg2cheb(A, 'norm')
    C = cheb2leg(B, 'norm')
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(A, C)), tol), 11)
    A = ml.zeros(1000, 1)
    A = ml.ml_set(A, 1, 1)
    B = leg2cheb(A, 'norm')
    C = cheb2leg(B, 'norm')
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(A, C)), ml.ml_mtimes(10, tol)), 12)
    N = 10
    seedRNG(0)
    c = ml.rand(N, 1)
    L = leg2cheb(ml.eye(N))
    err = ml.norm(ml.ml_sub(ml.ml_mtimes(ml.ml_ctranspose(L), c), leg2cheb(c, 'trans')), ml.inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, ml.ml_mtimes(10, tol)), 13)
    N = 514
    seedRNG(0)
    c = ml.rand(N, 1)
    L = leg2cheb(ml.eye(N))
    err = ml.norm(ml.ml_sub(ml.ml_mtimes(ml.ml_ctranspose(L), c), leg2cheb(c, 'trans')), ml.inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, ml.ml_mtimes(10, tol)), 14)
    return pass_
