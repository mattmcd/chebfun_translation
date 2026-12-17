"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebmatrix/test_flip.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
functionalBlock = LazySymbol('chebfun_target.translated.functionalBlock._class', 'functionalBlock')
operatorBlock = LazySymbol('chebfun_target.translated.operatorBlock._class', 'operatorBlock')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_flip(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    d = ml.ml_horzcat(ml.ml_neg(2), 2)
    x = chebfun('x', d)
    a11 = ml.sign(x)
    a12 = ml.ml_add(ml.cos(ml.ml_mtimes(ml.pi, x)), ml.ml_mtimes(1j, ml.sin(x)))
    a13 = operatorBlock.mult(ml.ml_power(x, 2))
    a21 = ml.pi
    a22 = ml.ml_mtimes(2, ml.pi)
    a23 = functionalBlock.sum(d)
    a31 = ml.atan(x)
    a32 = ml.abs(a11)
    a33 = operatorBlock.diff(d)
    A = ml.ml_vertcat(ml.ml_horzcat(a11, a12, a13), ml.ml_horzcat(a21, a22, a23), ml.ml_horzcat(a31, a32, a33))
    B = ml.flipud(A)
    count = 1
    for j in ml.ml_iter(ml.ml_colon(1, 3)):
        pass_ = ml.ml_set(pass_, ml.isequal(ml.ml_cell_get(A, 1, j), ml.ml_cell_get(B, 3, j)), count)
        count = ml.ml_add(count, 1)
    for j in ml.ml_iter(ml.ml_colon(1, 3)):
        pass_ = ml.ml_set(pass_, ml.isequal(ml.ml_cell_get(A, 2, j), ml.ml_cell_get(B, 2, j)), count)
        count = ml.ml_add(count, 1)
    B = ml.fliplr(A)
    for j in ml.ml_iter(ml.ml_colon(1, 3)):
        pass_ = ml.ml_set(pass_, ml.isequal(ml.ml_cell_get(A, j, 1), ml.ml_cell_get(B, j, 3)), count)
        count = ml.ml_add(count, 1)
    for j in ml.ml_iter(ml.ml_colon(1, 3)):
        pass_ = ml.ml_set(pass_, ml.isequal(ml.ml_cell_get(A, j, 2), ml.ml_cell_get(B, j, 2)), count)
        count = ml.ml_add(count, 1)
    return pass_
