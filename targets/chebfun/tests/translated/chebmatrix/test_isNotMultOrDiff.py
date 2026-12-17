"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebmatrix/test_isNotMultOrDiff.m via matlab-backends (NumPy)."""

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
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, linop.primitiveFunctionals, dom)
    Z = _out_0
    E = _out_1
    S = _out_2
    D = _out_3
    E = ml.ml_get(E, 1)
    D = ml.ml_get(D, chebfun(ml.sin, dom))
    _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, linop.primitiveOperators, dom)
    ZZ = _out_0
    I = _out_1
    DD = _out_2
    C = _out_3
    M = _out_4
    M = ml.ml_get(M, chebfun(ml.sin, dom))
    A = ml.ml_vertcat(ml.ml_horzcat(ZZ, DD), ml.ml_horzcat(C, M))
    pass_ = ml.ml_set(pass_, ml.all(ml.all(ml.ml_eq(ml.ml_getfield(A, 'isNotDiffOrInt'), ml.ml_vertcat(ml.ml_horzcat(1, 0), ml.ml_horzcat(0, 1))))), 1)
    B = ml.ml_vertcat(I, S)
    pass_ = ml.ml_set(pass_, ml.all(ml.all(ml.ml_eq(ml.ml_getfield(B, 'isNotDiffOrInt'), ml.ml_vertcat(1, 0)))), 2)
    C = ml.ml_mtimes(2, A)
    pass_ = ml.ml_set(pass_, ml.all(ml.all(ml.ml_eq(ml.ml_getfield(C, 'isNotDiffOrInt'), ml.ml_vertcat(ml.ml_horzcat(1, 0), ml.ml_horzcat(0, 1))))), 3)
    D = ml.ml_add(B, B)
    pass_ = ml.ml_set(pass_, ml.all(ml.all(ml.ml_eq(ml.ml_getfield(D, 'isNotDiffOrInt'), ml.ml_vertcat(1, 0)))), 4)
    E = ml.ml_mtimes(A, A)
    pass_ = ml.ml_set(pass_, ml.all(ml.all(ml.ml_eq(ml.ml_getfield(E, 'isNotDiffOrInt'), ml.ml_vertcat(ml.ml_horzcat(0, 0), ml.ml_horzcat(0, 0))))), 5)
    return pass_
