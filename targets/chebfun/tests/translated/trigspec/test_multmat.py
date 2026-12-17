"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/trigspec/test_multmat.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
trigspec = LazySymbol('chebfun_target.translated.trigspec._class', 'trigspec')
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_multmat(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    C = ml.ml_empty()
    R = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = trigtech.techPref()
    tol = ml.ml_mtimes(10, ml.ml_getfield(pref, 'chebfuneps'))
    m = 11
    f = chebfun((lambda x: ml.sin(ml.ml_mtimes(ml.pi, x))), m, 'trig')
    n = 31
    C = ml.zeros(n, 1)
    R = ml.zeros(n, 1)
    C = ml.ml_set(C, ml.ml_mrdivide(ml.ml_neg(1j), 2), 2)
    R = ml.ml_set(R, ml.ml_mrdivide(1j, 2), 2)
    Mexact = ml.toeplitz(C, R)
    M = trigspec.multmat(n, f)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.full(M), Mexact)), tol), 1)
    m = 11
    f = chebfun((lambda x: ml.sin(ml.ml_mtimes(ml.pi, x))), m, 'trig')
    n = 32
    C = ml.zeros(n, 1)
    R = ml.zeros(n, 1)
    C = ml.ml_set(C, ml.ml_mrdivide(ml.ml_neg(1j), 2), 2)
    R = ml.ml_set(R, ml.ml_mrdivide(1j, 2), 2)
    Mexact = ml.toeplitz(C, R)
    M = trigspec.multmat(n, f)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.full(M), Mexact)), tol), 2)
    m = 12
    f = chebfun((lambda x: ml.sin(ml.ml_mtimes(ml.pi, x))), m, 'trig')
    n = 15
    C = ml.zeros(n, 1)
    R = ml.zeros(n, 1)
    C = ml.ml_set(C, ml.ml_mrdivide(ml.ml_neg(1j), 2), 2)
    R = ml.ml_set(R, ml.ml_mrdivide(1j, 2), 2)
    Mexact = ml.toeplitz(C, R)
    M = trigspec.multmat(n, f)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.full(M), Mexact)), tol), 3)
    m = 12
    f = chebfun((lambda x: ml.sin(ml.ml_mtimes(ml.pi, x))), m, 'trig')
    n = 16
    C = ml.zeros(n, 1)
    R = ml.zeros(n, 1)
    C = ml.ml_set(C, ml.ml_mrdivide(ml.ml_neg(1j), 2), 2)
    R = ml.ml_set(R, ml.ml_mrdivide(1j, 2), 2)
    Mexact = ml.toeplitz(C, R)
    M = trigspec.multmat(n, f)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.full(M), Mexact)), tol), 4)
    return pass_
