"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/adchebfun/test_power.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
adchebfun = LazySymbol('chebfun_target.translated.adchebfun._class', 'adchebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_power() -> Any:
    pass_ = ml.ml_empty()
    pass_ = ml.zeros(3, 5)
    tolOrder = 1e-2
    tolDiff = 1e-14
    func = ml.ml_power
    _out_0, _out_1 = ml.ml_call_nargout(2, adchebfun.valueTestingBinary, func)
    err = _out_0
    lin = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tolDiff), 1, ml.ML_COLON)
    _out_0, _out_1 = ml.ml_call_nargout(2, adchebfun.taylorTestingBinary, func)
    order1 = _out_0
    order2 = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_and(ml.ml_lt(ml.max(ml.abs(ml.ml_sub(order1, 1))), tolOrder), ml.ml_lt(ml.max(ml.abs(ml.ml_sub(order2, 2))), tolOrder)), 2, ml.ML_COLON)
    pass_ = ml.ml_set(pass_, ml.ml_eq(lin, 0), 3, ml.ML_COLON)
    return pass_
