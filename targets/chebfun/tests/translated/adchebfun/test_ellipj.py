"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/adchebfun/test_ellipj.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
adchebfun = LazySymbol('chebfun_target.translated.adchebfun._class', 'adchebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_ellipj() -> Any:
    pass_ = ml.ml_empty()
    ellipj075 = (lambda f: ml.ellipj(f, 0.75))
    ellipj1 = (lambda f: ml.ellipj(f, 1))
    ellipFunctions = ml.ml_cell((ellipj075, ellipj1))
    numSteps = 6
    tol = 1e-2
    pass_ = ml.zeros(2, ml.numel(ellipFunctions))
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ellipFunctions))):
        _out_0, _out_1 = ml.ml_call_nargout(2, adchebfun.valueTesting, ml.ml_cell_get(ellipFunctions, k))
        err = _out_0
        lin = _out_1
        pass_ = ml.ml_set(pass_, ml.ml_eq(err, 0), 1, k)
        _out_0, _out_1 = ml.ml_call_nargout(2, adchebfun.taylorTesting, ml.ml_cell_get(ellipFunctions, k), numSteps, 3)
        order1 = _out_0
        order2 = _out_1
        pass_ = ml.ml_set(pass_, ml.ml_and(ml.ml_lt(ml.max(ml.abs(ml.ml_sub(order1, 1))), tol), ml.ml_lt(ml.max(ml.abs(ml.ml_sub(order2, 2))), tol)), 2, k)
        pass_ = ml.ml_set(pass_, ml.ml_eq(lin, 0), 3, k)
    return pass_
