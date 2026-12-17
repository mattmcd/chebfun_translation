"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebmatrix/test_size.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebmatrix = LazySymbol('chebfun_target.translated.chebmatrix._class', 'chebmatrix')
functionalBlock = LazySymbol('chebfun_target.translated.functionalBlock._class', 'functionalBlock')
operatorBlock = LazySymbol('chebfun_target.translated.operatorBlock._class', 'operatorBlock')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_size(pref: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    x = chebfun((lambda x: x))
    D = operatorBlock.diff()
    S = functionalBlock.sum()
    ff = chebmatrix(ml.ml_horzcat(x, x, x))
    A = ml.ml_vertcat(ml.ml_horzcat(D, D, D), ml.ml_horzcat(S, S, S))
    B = ml.ml_vertcat(ml.ml_horzcat(D, x), ml.ml_horzcat(S, 1))
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.size(ff), ml.ml_horzcat(1, 3))), 1)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.size(ml.ml_ctranspose(ff)), ml.ml_horzcat(3, 1))), 2)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.size(A), ml.ml_horzcat(2, 3))), 3)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.size(ml.ml_ctranspose(A)), ml.ml_horzcat(3, 2))), 4)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.size(B), ml.ml_horzcat(2, 2))), 5)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.size(B), ml.ml_horzcat(2, 2))), 6)
    return pass_
