"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/misc/test_nufft2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_nufft2(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    Y = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    ml.rng(0)
    M = 100
    N = 103
    m = 105
    n = 101
    C = ml.ml_add(ml.rand(m, n), ml.ml_mtimes(1j, ml.rand(m, n)))
    x = ml.rand(M, N)
    y = ml.rand(M, N)
    F = chebfun.nufft2(C, x, y)
    Y = ml.zeros(M, N)
    for j in ml.ml_iter(ml.ml_colon(1, M)):
        for k in ml.ml_iter(ml.ml_colon(1, N)):
            Y = ml.ml_set(Y, ml.ml_mtimes(ml.ml_mtimes(ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(2), ml.pi), 1j), ml.ml_get(y, j, k)), ml.ml_colon(0, ml.ml_sub(m, 1)))), C), ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(2), ml.pi), 1j), ml.ml_get(x, j, k)), ml.ml_ctranspose(ml.ml_colon(0, ml.ml_sub(n, 1)))))), j, k)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.ml_mrdivide(ml.norm(ml.ml_sub(F, Y)), ml.norm(C)), ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(10, M), N), ml.eps)), 1)
    return pass_
