"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_jaccoeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
jacpoly = LazySymbol('chebfun_target.translated.jacpoly', 'jacpoly')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_jaccoeffs(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    seedRNG(42)
    n = 10
    a = 0.1
    b = ml.ml_neg(0.3)
    J = jacpoly(ml.ml_colon(0, n), a, b)
    c = ml.rand(ml.ml_add(n, 1), 1)
    f = ml.ml_mtimes(J, c)
    err = ml.norm(ml.ml_sub(c, ml.ml_dispatch('jaccoeffs', f, ml.ml_add(n, 1), a, b)), ml.inf)
    tol = ml.ml_mtimes(1e2, ml.eps)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 1)
    n = 11
    a = 1.1
    b = ml.ml_neg(0.9)
    J = jacpoly(ml.ml_colon(0, n), a, b, ml.ml_horzcat(ml.ml_neg(1), 0, 1))
    c = ml.rand(ml.ml_add(n, 1), 1)
    f = ml.ml_mtimes(J, c)
    err = ml.norm(ml.ml_sub(c, ml.ml_dispatch('jaccoeffs', f, ml.ml_add(n, 1), a, b)), ml.inf)
    tol = ml.ml_mtimes(ml.ml_mtimes(10, ml.ml_dispatch('vscale', f)), ml.eps)
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tol), 2)
    f = chebfun(ml.exp)
    err1 = ml.norm(ml.ml_sub(ml.ml_dispatch('jaccoeffs', f, ml.ml_neg(0.5), ml.ml_neg(0.5)), ml.ml_dispatch('jaccoeffs', f, ml.ml_add(ml.ml_neg(0.5), ml.eps), ml.ml_neg(0.5))), ml.inf)
    err2 = ml.norm(ml.ml_sub(ml.ml_dispatch('jaccoeffs', f, 0.5, 0.5), ml.ml_dispatch('jaccoeffs', f, ml.ml_add(0.5, ml.eps), 0.5)), ml.inf)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_add(err1, err2), 1e-12), 3)
    return pass_
