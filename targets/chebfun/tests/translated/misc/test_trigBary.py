"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/misc/test_trigBary.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')
trigBary = LazySymbol('chebfun_target.translated.trigBary', 'trigBary')
trigBaryWeights = LazySymbol('chebfun_target.translated.trigBaryWeights', 'trigBaryWeights')
trigpts = LazySymbol('chebfun_target.translated.trigpts', 'trigpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_trigBary(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    seedRNG(3453)
    xr = ml.ml_sub(ml.ml_mtimes(2, ml.rand(1000, 1)), 1)
    tol = 1.0e-12
    p1 = (lambda x: ml.ml_add(ml.ml_sub(ml.ml_add(ml.ml_sub(ml.cos(ml.ml_mtimes(ml.ml_mtimes(4, ml.pi), x)), ml.ml_mtimes(2, ml.sin(ml.ml_mtimes(ml.ml_mtimes(3, ml.pi), x)))), ml.ml_mtimes(3, ml.sin(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x)))), ml.ml_mtimes(2, ml.cos(ml.ml_mtimes(ml.pi, x)))), 1))
    xk = trigpts(10, ml.ml_horzcat(ml.ml_neg(1), 1))
    y = trigBary(xr, ml.ml_get(p1, xk), xk, ml.ml_horzcat(ml.ml_neg(1), 1))
    err = ml.norm(ml.ml_sub(ml.ml_get(p1, xr), y), ml.Inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 1)
    xk = trigpts(1001, ml.ml_horzcat(ml.ml_neg(1), 1))
    y = trigBary(xr, ml.ml_get(p1, xk), xk, ml.ml_horzcat(ml.ml_neg(1), 1))
    err = ml.norm(ml.ml_sub(ml.ml_get(p1, xr), y), ml.Inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 2)
    xk = trigpts(10, ml.ml_horzcat(ml.ml_neg(1), 1))
    y = trigBary(xk, ml.ml_get(p1, xk), xk, ml.ml_horzcat(ml.ml_neg(1), 1))
    err = ml.norm(ml.ml_sub(ml.ml_get(p1, xk), y), ml.Inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 3)
    xk = chebpts(8, ml.ml_horzcat(ml.ml_neg(1), 1), 1)
    p2 = (lambda x: ml.ml_add(ml.ml_sub(ml.ml_add(ml.ml_mtimes(2, ml.sin(ml.ml_mtimes(ml.ml_mtimes(3, ml.pi), x))), ml.ml_mtimes(3, ml.sin(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x)))), ml.ml_mtimes(2, ml.cos(ml.ml_mtimes(ml.pi, x)))), 1))
    y = trigBary(xr, ml.ml_get(p2, xk), xk, ml.ml_horzcat(ml.ml_neg(1), 1))
    err = ml.norm(ml.ml_sub(ml.ml_get(p2, xr), y), ml.Inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 4)
    q = (lambda x: ml.ml_horzcat(ml.ml_add(0.45, ml.sin(ml.ml_mtimes(ml.pi, x))), ml.ml_add(ml.ml_add(0.32, ml.sin(ml.ml_mtimes(ml.pi, x))), ml.cos(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x)))))
    tol = 1e-10
    xk = ml.ml_add(ml.ml_neg(2), ml.ml_mtimes(4, ml.rand(8, 1)))
    xr = ml.ml_add(ml.ml_neg(2), ml.ml_mtimes(4, ml.rand(100, 1)))
    difference = ml.ml_sub(ml.ml_get(q, xr), trigBary(xr, ml.ml_get(q, xk), xk, ml.ml_horzcat(ml.ml_neg(2), 2)))
    err = ml.norm(ml.ml_get(difference, ml.ML_COLON), ml.Inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 5)
    difference = ml.ml_sub(ml.ml_get(q, xk), trigBary(xk, ml.ml_get(q, xk), xk, ml.ml_horzcat(ml.ml_neg(2), 2)))
    err = ml.norm(ml.ml_get(difference, ml.ML_COLON), ml.Inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 6)
    n = 2500
    w = trigBaryWeights(ml.sort(ml.rand(n, 1)))
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(w), n), 7)
    xk = ml.ml_transpose(ml.ml_horzcat(ml.ml_neg(1), ml.ml_sub(ml.ml_mrdivide(ml.ml_neg(1), 3), ml.eps), ml.ml_sub(ml.ml_mrdivide(1, 3), ml.eps), 1))
    fvals = ml.ml_vertcat(1, 1, 1, ml.ml_add(1, ml.eps))
    dom = ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi)
    y = trigBary(2, fvals, xk, dom)
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isinf(y))) and ml.ml_bool(ml.ml_not(ml.isnan(y))))) and ml.ml_bool(ml.ml_lt(ml.abs(ml.ml_sub(y, 1)), ml.ml_mtimes(10, ml.eps)))), 8)
    w = trigBaryWeights(ml.ml_transpose(ml.linspace(ml.ml_neg(1), 1, 4)))
    w_ex = ml.ml_vertcat(0.38883657630910357, ml.ml_neg(1.0), 1.0, ml.ml_neg(0.38883657630910357))
    err = ml.norm(ml.ml_sub(ml.abs(w), ml.abs(w_ex)), ml.Inf)
    tol = ml.ml_mtimes(10, ml.eps)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 9)
    return pass_
