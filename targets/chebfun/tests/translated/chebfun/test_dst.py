"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_dst.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_dst(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    DST3 = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    n = 15
    seedRNG(42)
    R = ml.rand(n)
    tol = ml.ml_mtimes(50, ml.eps)
    for k in ml.ml_iter(ml.ml_colon(1, 8)):
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(chebfun.idst(chebfun.dst(R, 1), 1), R)), tol), k)
    N = 15
    x = ml.rand(N, 2)
    tol = ml.ml_mtimes(100, ml.eps)
    DST1 = ml.sin(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mrdivide(ml.pi, ml.ml_add(N, 1)), ml.ml_ctranspose(ml.ml_add(ml.ml_colon(0, ml.ml_sub(N, 1)), 1))), ml.ml_add(ml.ml_colon(0, ml.ml_sub(N, 1)), 1)))
    y = ml.ml_mtimes(DST1, x)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(y, chebfun.dst(x, 1))), tol), 9)
    DST2 = ml.sin(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mrdivide(ml.pi, N), ml.ml_ctranspose(ml.ml_add(ml.ml_colon(0, ml.ml_sub(N, 1)), 1))), ml.ml_add(ml.ml_colon(0, ml.ml_sub(N, 1)), ml.ml_mrdivide(1, 2))))
    y = ml.ml_mtimes(DST2, x)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(y, chebfun.dst(x, 2))), tol), 10)
    DST3 = ml.sin(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mrdivide(ml.pi, N), ml.ml_ctranspose(ml.ml_add(ml.ml_colon(0, ml.ml_sub(N, 1)), ml.ml_mrdivide(1, 2)))), ml.ml_add(ml.ml_colon(0, ml.ml_sub(N, 1)), 1)))
    DST3 = ml.ml_set(DST3, ml.ml_mtimes(0.5, ml.ml_get(DST3, ml.ML_COLON, ml.ml_end(DST3, 1, 2))), ml.ML_COLON, ml.ml_end(DST3, 1, 2))
    y = ml.ml_mtimes(DST3, x)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(y, chebfun.dst(x, 3))), tol), 11)
    DST4 = ml.sin(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mrdivide(ml.pi, N), ml.ml_ctranspose(ml.ml_add(ml.ml_colon(0, ml.ml_sub(N, 1)), ml.ml_mrdivide(1, 2)))), ml.ml_add(ml.ml_colon(0, ml.ml_sub(N, 1)), ml.ml_mrdivide(1, 2))))
    y = ml.ml_mtimes(DST4, x)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(y, chebfun.dst(x, 4))), ml.ml_mtimes(10, tol)), 12)
    DST5 = ml.sin(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mrdivide(ml.pi, ml.ml_add(N, ml.ml_mrdivide(1, 2))), ml.ml_ctranspose(ml.ml_add(ml.ml_colon(0, ml.ml_sub(N, 1)), 1))), ml.ml_add(ml.ml_colon(0, ml.ml_sub(N, 1)), 1)))
    y = ml.ml_mtimes(DST5, x)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(y, chebfun.dst(x, 5))), ml.ml_mtimes(10, tol)), 13)
    DST6 = ml.sin(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mrdivide(ml.pi, ml.ml_add(N, ml.ml_mrdivide(1, 2))), ml.ml_ctranspose(ml.ml_add(ml.ml_colon(0, ml.ml_sub(N, 1)), 1))), ml.ml_add(ml.ml_colon(0, ml.ml_sub(N, 1)), ml.ml_mrdivide(1, 2))))
    y = ml.ml_mtimes(DST6, x)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(y, chebfun.dst(x, 6))), ml.ml_mtimes(10, tol)), 14)
    DST7 = ml.sin(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mrdivide(ml.pi, ml.ml_add(N, ml.ml_mrdivide(1, 2))), ml.ml_ctranspose(ml.ml_add(ml.ml_colon(0, ml.ml_sub(N, 1)), ml.ml_mrdivide(1, 2)))), ml.ml_add(ml.ml_colon(0, ml.ml_sub(N, 1)), 1)))
    y = ml.ml_mtimes(DST7, x)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(y, chebfun.dst(x, 7))), ml.ml_mtimes(10, tol)), 15)
    DST8 = ml.sin(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mrdivide(ml.pi, ml.ml_add(N, ml.ml_mrdivide(1, 2))), ml.ml_ctranspose(ml.ml_add(ml.ml_colon(0, ml.ml_sub(N, 1)), ml.ml_mrdivide(1, 2)))), ml.ml_add(ml.ml_colon(0, ml.ml_sub(N, 1)), ml.ml_mrdivide(1, 2))))
    y = ml.ml_mtimes(DST8, x)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(y, chebfun.dst(x, 8))), ml.ml_mtimes(10, tol)), 16)
    y = ml.ml_mldivide(DST1, x)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(y, chebfun.idst(x, 1))), tol), 17)
    y = ml.ml_mldivide(DST2, x)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(y, chebfun.idst(x, 2))), tol), 18)
    y = ml.ml_mldivide(DST3, x)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(y, chebfun.idst(x, 3))), tol), 19)
    y = ml.ml_mldivide(DST4, x)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(y, chebfun.idst(x, 4))), tol), 20)
    y = ml.ml_mldivide(DST5, x)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(y, chebfun.idst(x, 5))), tol), 21)
    y = ml.ml_mldivide(DST6, x)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(y, chebfun.idst(x, 6))), tol), 22)
    y = ml.ml_mldivide(DST7, x)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(y, chebfun.idst(x, 7))), tol), 23)
    pass_ = ml.ml_set(pass_, ml.true, 24)
    c = ml.ml_add(ml.rand(10, 1), ml.ml_mtimes(1j, ml.rand(10, 1)))
    for j in ml.ml_iter(ml.ml_colon(1, 8)):
        v1 = chebfun.dst(c, j)
        v2 = ml.ml_add(chebfun.dst(ml.real(c), j), ml.ml_mtimes(1j, chebfun.dst(ml.imag(c), j)))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(v1, v2)), tol), ml.ml_add(24, j))
    return pass_
