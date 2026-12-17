"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/linop/test_concatenation.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebcolloc2 = LazySymbol('chebfun_target.translated.chebcolloc2._class', 'chebcolloc2')
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')
operatorBlock = LazySymbol('chebfun_target.translated.operatorBlock._class', 'operatorBlock')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_concatenation() -> Any:
    pass_ = ml.ml_empty()
    pref = ml.ml_empty()
    I = operatorBlock.eye(ml.ml_horzcat(0, 2))
    D = operatorBlock.diff(ml.ml_horzcat(0, 1, 2))
    x = chebfun('x', ml.ml_horzcat(0, 2))
    X = operatorBlock.mult(x)
    pref = cheboppref()
    pref = ml.ml_setfield(pref, 'discretization', chebcolloc2)
    A = ml.ml_add(I, ml.ml_mtimes(2, X))
    B = ml.ml_mpower(D, 2)
    C = ml.ml_horzcat(A, A)
    C5 = ml.ml_dispatch('matrix', C, 5, pref)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.size(C5), ml.ml_horzcat(5, 10))), 1)
    C = ml.ml_vertcat(A, A)
    C5 = ml.ml_dispatch('matrix', C, 5, pref)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.size(C5), ml.ml_horzcat(10, 5))), 2)
    C = ml.ml_horzcat(A, B)
    C5 = ml.ml_dispatch('matrix', C, ml.ml_horzcat(5, 5), pref)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.size(C5), ml.ml_horzcat(10, 20))), 3)
    C = ml.ml_vertcat(A, B)
    C5 = ml.ml_dispatch('matrix', C, ml.ml_horzcat(5, 5), pref)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.size(C5), ml.ml_horzcat(20, 10))), 4)
    C = ml.ml_horzcat(A, B)
    E = ml.ml_vertcat(C, ml.ml_mtimes(2, C))
    C5 = ml.ml_dispatch('matrix', C, ml.ml_horzcat(5, 5), pref)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.size(C5), ml.ml_horzcat(10, 20))), 5)
    C = ml.ml_horzcat(A, x)
    C5 = ml.ml_dispatch('matrix', C, 5, pref)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.size(C5), ml.ml_horzcat(5, 6))), 6)
    E = ml.ml_vertcat(C, C)
    C5 = ml.ml_dispatch('matrix', C, 5, pref)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.size(C5), ml.ml_horzcat(5, 6))), 7)
    x = chebfun('x', ml.ml_horzcat(0, 0.5, 2))
    C5 = ml.ml_dispatch('matrix', ml.ml_horzcat(x, D), ml.ml_horzcat(5, 5, 5), pref)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.size(C5), ml.ml_horzcat(15, 16))), 8)
    return pass_
