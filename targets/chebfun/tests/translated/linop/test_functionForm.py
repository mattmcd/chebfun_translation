"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/linop/test_functionForm.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
operatorBlock = LazySymbol('chebfun_target.translated.operatorBlock._class', 'operatorBlock')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_functionForm() -> Any:
    pass_ = ml.ml_empty()
    err = ml.ml_empty()
    dom = ml.ml_horzcat(ml.ml_neg(2), 2)
    I = operatorBlock.eye(dom)
    D = operatorBlock.diff(dom)
    Z = operatorBlock.zeros(dom)
    x = chebfun('x', dom)
    u = ml.sin(ml.ml_power(x, 2))
    U = operatorBlock.mult(u)
    eyeop = ml.ml_dispatch('toFunction', I)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_get(eyeop, u), u)), 1)
    diffop = ml.ml_dispatch('toFunction', D)
    TwoX = ml.ml_get(diffop, ml.ml_times(x, x))
    TwoXAgain = ml.ml_mtimes(D, ml.ml_times(x, x))
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_mtimes(2, x), TwoX)), 2)
    multop = ml.ml_dispatch('toFunction', U)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_get(multop, ml.ml_add(x, 1)), ml.ml_times(u, ml.ml_add(x, 1)))), 3)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_get(multop, ml.ml_add(x, 1)), ml.ml_mtimes(U, ml.ml_add(x, 1)))), 4)
    pass_ = ml.ml_lt(err, 1e-14)
    return pass_
