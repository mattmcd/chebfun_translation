"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/linop/test_mult_op.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebpoly = LazySymbol('chebfun_target.translated.chebpoly', 'chebpoly')
operatorBlock = LazySymbol('chebfun_target.translated.operatorBlock._class', 'operatorBlock')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_mult_op() -> Any:
    pass_ = ml.ml_empty()
    err = ml.ml_empty()
    tol = 1e-14
    d = ml.ml_horzcat(0, 2)
    x = chebfun('x', d)
    f = ml.sin(ml.exp(ml.ml_mtimes(2, x)))
    g = ml.ml_sub(ml.ml_power(x, 3), ml.cos(x))
    F = operatorBlock.mult(f)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_mtimes(F, g), ml.ml_times(f, g))), 1)
    f = ml.abs(f)
    F = operatorBlock.mult(f)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_mtimes(F, g), ml.ml_times(f, g))), 2)
    h = ml.cos(x)
    M = operatorBlock.mult(h)
    V = chebpoly(ml.ml_colon(1, 4), d)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_mtimes(M, V), ml.ml_times(ml.repmat(h, 1, 4), V))), 3)
    pass_ = ml.ml_lt(err, tol)
    return pass_
