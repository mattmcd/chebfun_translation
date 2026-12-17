"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/operatorBlock/test_isNotMultOrDiff.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
linop = LazySymbol('chebfun_target.translated.linop._class', 'linop')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_isNotMultOrDiff(_unused_0: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    dom = ml.ml_horzcat(0, 2)
    _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, linop.primitiveOperators, dom)
    Z = _out_0
    I = _out_1
    D = _out_2
    C = _out_3
    M = _out_4
    M = ml.ml_get(M, chebfun(ml.sin, dom))
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.ml_getfield(Z, 'isNotDiffOrInt'), 1), 1)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.ml_getfield(I, 'isNotDiffOrInt'), 1), 2)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.ml_getfield(D, 'isNotDiffOrInt'), 0), 3)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.ml_getfield(C, 'isNotDiffOrInt'), 0), 4)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.ml_getfield(M, 'isNotDiffOrInt'), 1), 5)
    A = ml.ml_add(Z, I)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.ml_getfield(A, 'isNotDiffOrInt'), 1), 6)
    A = ml.ml_add(Z, D)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.ml_getfield(A, 'isNotDiffOrInt'), 0), 7)
    A = ml.ml_mtimes(M, Z)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.ml_getfield(A, 'isNotDiffOrInt'), 1), 8)
    A = ml.ml_mtimes(C, Z)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.ml_getfield(A, 'isNotDiffOrInt'), 1), 9)
    A = ml.ml_add(C, M)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.ml_getfield(A, 'isNotDiffOrInt'), 0), 10)
    A = ml.ml_mtimes(2, M)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.ml_getfield(A, 'isNotDiffOrInt'), 1), 11)
    A = ml.ml_mtimes(2, D)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.ml_getfield(A, 'isNotDiffOrInt'), 0), 12)
    return pass_
