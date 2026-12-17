"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/adchebfun/test_plusMinus.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
adchebfun = LazySymbol('chebfun_target.translated.adchebfun._class', 'adchebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_plusMinus() -> Any:
    pass_ = ml.ml_empty()
    funcList = ml.ml_cell((ml.ml_add, ml.ml_sub))
    pass_ = ml.zeros(ml.ml_mtimes(3, ml.numel(funcList)), 5)
    tolOrder = 1e-2
    tolDiff = 1e-14
    for funcCounter in ml.ml_iter(ml.ml_colon(1, ml.length(funcList))):
        func = ml.ml_cell_get(funcList, funcCounter)
        _out_0, _out_1 = ml.ml_call_nargout(2, adchebfun.valueTestingBinary, func)
        err = _out_0
        lin = _out_1
        pass_ = ml.ml_set(pass_, ml.ml_eq(err, 0), ml.ml_add(ml.ml_mtimes(3, ml.ml_sub(funcCounter, 1)), 1), ml.ML_COLON)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, adchebfun.taylorTestingBinary, func)
        order1 = _out_0
        order2 = _out_1
        nDiff2 = _out_2
        pass_ = ml.ml_set(pass_, ml.ml_and(ml.ml_lt(ml.max(ml.abs(ml.ml_sub(order1, 1))), tolOrder), ml.ml_lt(ml.max(ml.abs(nDiff2)), tolDiff)), ml.ml_add(ml.ml_mtimes(3, ml.ml_sub(funcCounter, 1)), 2), ml.ML_COLON)
        pass_ = ml.ml_set(pass_, ml.ml_eq(lin, 1), ml.ml_add(ml.ml_mtimes(3, ml.ml_sub(funcCounter, 1)), 3), ml.ML_COLON)
    return pass_
