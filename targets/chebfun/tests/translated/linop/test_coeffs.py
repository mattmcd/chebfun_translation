"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/linop/test_coeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
operatorBlock = LazySymbol('chebfun_target.translated.operatorBlock._class', 'operatorBlock')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_coeffs() -> Any:
    pass_ = ml.ml_empty()
    err = ml.ml_empty()
    dom = ml.ml_horzcat(ml.ml_sub(ml.ml_neg(2), 0.5), 1, 2)
    I = operatorBlock.eye(dom)
    D = operatorBlock.diff(dom)
    Z = operatorBlock.zeros(dom)
    x = chebfun('x', dom)
    u = ml.sin(ml.ml_power(x, 2))
    U = operatorBlock.mult(u)
    Ic = ml.ml_dispatch('toCoeff', I)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_cell_get(Ic, 1), ml.ml_power(x, 0))), 1)
    Dc = ml.ml_dispatch('toCoeff', D)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_cell_get(Dc, 1), ml.ml_power(x, 0))), 2)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_cell_get(Dc, 2), 0)), 3)
    Uc = ml.ml_dispatch('toCoeff', U)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_cell_get(Uc, 1), u)), 4)
    A = ml.ml_mtimes(D, ml.ml_add(I, ml.ml_mtimes(U, D)))
    Ac = ml.ml_dispatch('toCoeff', A)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_cell_get(Ac, 1), u)), 5)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_cell_get(Ac, 2), ml.ml_add(ml.diff(u), 1))), 6)
    err = ml.ml_set(err, ml.norm(ml.ml_sub(ml.ml_cell_get(Ac, 3), 0)), 7)
    pass_ = ml.ml_lt(err, 1e-15)
    return pass_
