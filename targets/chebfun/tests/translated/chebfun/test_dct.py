"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_dct.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
seedRNG = LazySymbol('chebfun_target.translated.seedRNG', 'seedRNG')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_dct(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    DCT1 = ml.ml_empty()
    DCT3 = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    n = 5
    seedRNG(42)
    R = ml.rand(n)
    tol = ml.ml_mtimes(n, ml.eps)
    for k in ml.ml_iter(ml.ml_colon(1, 8)):
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(chebfun.idct(chebfun.dct(R, 1), 1), R)), tol), k)
    N = 13
    x = ml.rand(N, 2)
    tol = ml.ml_mtimes(50, ml.eps)
    DCT1 = ml.cos(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mrdivide(ml.pi, ml.ml_sub(N, 1)), ml.ml_ctranspose(ml.ml_colon(0, ml.ml_sub(N, 1)))), ml.ml_colon(0, ml.ml_sub(N, 1))))
    DCT1 = ml.ml_set(DCT1, ml.ml_mtimes(0.5, ml.ml_get(DCT1, ml.ML_COLON, ml.ml_horzcat(1, ml.ml_end(DCT1, 1, 2)))), ml.ML_COLON, ml.ml_horzcat(1, ml.ml_end(DCT1, 1, 2)))
    y = ml.ml_mtimes(DCT1, x)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(y, chebfun.dct(x, 1))), tol), 9)
    DCT2 = ml.cos(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mrdivide(ml.pi, N), ml.ml_ctranspose(ml.ml_colon(0, ml.ml_sub(N, 1)))), ml.ml_add(ml.ml_colon(0, ml.ml_sub(N, 1)), ml.ml_mrdivide(1, 2))))
    y = ml.ml_mtimes(DCT2, x)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(y, chebfun.dct(x, 2))), tol), 10)
    DCT3 = ml.cos(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mrdivide(ml.pi, N), ml.ml_ctranspose(ml.ml_add(ml.ml_colon(0, ml.ml_sub(N, 1)), ml.ml_mrdivide(1, 2)))), ml.ml_colon(0, ml.ml_sub(N, 1))))
    DCT3 = ml.ml_set(DCT3, ml.ml_mtimes(0.5, ml.ml_get(DCT3, ml.ML_COLON, 1)), ml.ML_COLON, 1)
    y = ml.ml_mtimes(DCT3, x)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(y, chebfun.dct(x, 3))), tol), 11)
    DCT4 = ml.cos(ml.ml_mtimes(ml.ml_mtimes(ml.ml_mrdivide(ml.pi, N), ml.ml_ctranspose(ml.ml_add(ml.ml_colon(0, ml.ml_sub(N, 1)), ml.ml_mrdivide(1, 2)))), ml.ml_add(ml.ml_colon(0, ml.ml_sub(N, 1)), ml.ml_mrdivide(1, 2))))
    y = ml.ml_mtimes(DCT4, x)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(y, chebfun.dct(x, 4))), ml.ml_mtimes(10, tol)), 12)
    DCT5 = ml.cos(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(ml.pi, ml.ml_ctranspose(ml.ml_colon(0, ml.ml_sub(N, 1)))), ml.ml_colon(0, ml.ml_sub(N, 1))), ml.ml_sub(N, ml.ml_mrdivide(1, 2))))
    y = ml.ml_mtimes(DCT5, x)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(y, chebfun.dct(x, 5))), ml.ml_mtimes(10, tol)), 13)
    DCT6 = ml.cos(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(ml.pi, ml.ml_ctranspose(ml.ml_colon(0, ml.ml_sub(N, 1)))), ml.ml_add(ml.ml_colon(0, ml.ml_sub(N, 1)), ml.ml_mrdivide(1, 2))), ml.ml_sub(N, ml.ml_mrdivide(1, 2))))
    y = ml.ml_mtimes(DCT6, x)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(y, chebfun.dct(x, 6))), ml.ml_mtimes(10, tol)), 14)
    DCT7 = ml.cos(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(ml.pi, ml.ml_ctranspose(ml.ml_add(ml.ml_colon(0, ml.ml_sub(N, 1)), ml.ml_mrdivide(1, 2)))), ml.ml_colon(0, ml.ml_sub(N, 1))), ml.ml_sub(N, ml.ml_mrdivide(1, 2))))
    y = ml.ml_mtimes(DCT7, x)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(y, chebfun.dct(x, 7))), ml.ml_mtimes(10, tol)), 15)
    DCT8 = ml.cos(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(ml.pi, ml.ml_ctranspose(ml.ml_add(ml.ml_colon(0, ml.ml_sub(N, 1)), ml.ml_mrdivide(1, 2)))), ml.ml_add(ml.ml_colon(0, ml.ml_sub(N, 1)), ml.ml_mrdivide(1, 2))), ml.ml_add(N, ml.ml_mrdivide(1, 2))))
    y = ml.ml_mtimes(DCT8, x)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(y, chebfun.dct(x, 8))), ml.ml_mtimes(10, tol)), 16)
    y = ml.ml_mldivide(DCT1, x)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(y, chebfun.idct(x, 1))), tol), 17)
    y = ml.ml_mldivide(DCT2, x)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(y, chebfun.idct(x, 2))), tol), 18)
    y = ml.ml_mldivide(DCT3, x)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(y, chebfun.idct(x, 3))), tol), 19)
    y = ml.ml_mldivide(DCT4, x)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(y, chebfun.idct(x, 4))), tol), 20)
    y = ml.ml_mldivide(DCT5, x)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(y, chebfun.idct(x, 5))), tol), 21)
    y = ml.ml_mldivide(DCT6, x)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(y, chebfun.idct(x, 6))), tol), 22)
    y = ml.ml_mldivide(DCT7, x)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(y, chebfun.idct(x, 7))), tol), 23)
    y = ml.ml_mldivide(DCT8, x)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(y, chebfun.idct(x, 8))), tol), 24)
    c = ml.ml_add(ml.rand(10, 1), ml.ml_mtimes(1j, ml.rand(10, 1)))
    for j in ml.ml_iter(ml.ml_colon(1, 8)):
        v1 = chebfun.dct(c, j)
        v2 = ml.ml_add(chebfun.dct(ml.real(c), j), ml.ml_mtimes(1j, chebfun.dct(ml.imag(c), j)))
        pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(v1, v2)), tol), ml.ml_add(24, j))
    return pass_
