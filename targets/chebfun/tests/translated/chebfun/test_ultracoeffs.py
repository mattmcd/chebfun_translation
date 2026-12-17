"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_ultracoeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
legpoly = LazySymbol('chebfun_target.translated.legpoly', 'legpoly')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')
ultracoeffs = LazySymbol('chebfun_target.translated.ultracoeffs', 'ultracoeffs')
ultrapoly = LazySymbol('chebfun_target.translated.ultrapoly', 'ultrapoly')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_ultracoeffs(_unused_0: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    seedRNG(42)
    tol = ml.ml_mtimes(1e2, ml.eps)
    n = 10
    lam = 0.1
    C = ultrapoly(ml.ml_colon(0, n), lam)
    c = ml.rand(ml.ml_add(n, 1), 1)
    err = ml.norm(ml.ml_sub(c, ultracoeffs(ml.ml_mtimes(C, c), ml.ml_add(n, 1), lam)), ml.inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 1)
    n = 10
    L = legpoly(ml.ml_colon(0, n))
    c = ml.rand(ml.ml_add(n, 1), 1)
    err = ml.norm(ml.ml_sub(c, ultracoeffs(ml.ml_mtimes(L, c), ml.ml_add(n, 1), 0.5)), ml.inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 2)
    f = chebfun(ml.exp)
    err = ml.norm(ml.ml_sub(ml.ml_dispatch('legcoeffs', f), ultracoeffs(f, 0.5)), ml.inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 3)
    f = chebfun(ml.exp)
    err = ml.norm(ml.ml_sub(ml.chebcoeffs(f, 'kind', 2), ultracoeffs(f, 1)), ml.inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 4)
    return pass_
