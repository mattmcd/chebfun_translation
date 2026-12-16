"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/misc/test_ultrapoly.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
jacpoly = LazySymbol('chebfun_target.translated.jacpoly', 'jacpoly')
jacpts = LazySymbol('chebfun_target.translated.jacpts', 'jacpts')
ultrapoly = LazySymbol('chebfun_target.translated.ultrapoly', 'ultrapoly')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_ultrapoly(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = 1e-14
    lambda_ = 2.1
    U = ultrapoly(10, lambda_)
    r = ml.roots(U)
    exact = jacpts(10, ml.ml_sub(lambda_, 0.5), ml.ml_sub(lambda_, 0.5))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sort(r), ml.sort(exact))), tol), 1)
    lambda_ = 1.9
    U = ultrapoly(11, lambda_)
    r = ml.roots(U)
    exact = jacpts(11, ml.ml_sub(lambda_, 0.5), ml.ml_sub(lambda_, 0.5))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sort(r), ml.sort(exact))), tol), 2)
    lambda_ = 1.9
    U = ultrapoly(ml.ml_colon(0, 15), lambda_)
    J = jacpoly(ml.ml_colon(0, 15), ml.ml_sub(lambda_, 0.5), ml.ml_sub(lambda_, 0.5))
    x = ml.ml_ctranspose(ml.linspace(ml.ml_neg(1), 1, 100))
    UU = ml.ml_get(U, x, ml.ML_COLON)
    JJ = ml.ml_get(J, x, ml.ML_COLON)
    A = ml.ml_rdivide(UU, JJ)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(A, ml.ml_mtimes(ml.ones(100, 1), ml.ml_get(A, 1, ml.ML_COLON)))), ml.ml_mtimes(1e4, tol)), 3)
    lambda_ = 4
    U = ultrapoly(ml.ml_colon(0, 15), lambda_)
    J = jacpoly(ml.ml_colon(0, 15), ml.ml_sub(lambda_, 0.5), ml.ml_sub(lambda_, 0.5))
    x = ml.ml_ctranspose(ml.linspace(ml.ml_neg(1), 1, 100))
    UU = ml.ml_get(U, x, ml.ML_COLON)
    JJ = ml.ml_get(J, x, ml.ML_COLON)
    A = ml.ml_rdivide(UU, JJ)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(A, ml.ml_mtimes(ml.ones(100, 1), ml.ml_get(A, 1, ml.ML_COLON)))), ml.ml_mtimes(1e5, tol)), 4)
    lambda_ = 0.25
    U = ultrapoly(ml.ml_horzcat(0, 2, 3), lambda_)
    C = ml.chebcoeffs(U)
    tru = ml.ml_vertcat(ml.ml_horzcat(1, 0.0625, 0), ml.ml_horzcat(0, 0, 0.078125), ml.ml_horzcat(0, 0.3125, 0), ml.ml_horzcat(0, 0, 0.234375))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.all(ml.ml_eq(ml.size(C), ml.size(tru)))) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(C, ml.ML_COLON), ml.ml_get(tru, ml.ML_COLON))), tol))), 5)
    return pass_
