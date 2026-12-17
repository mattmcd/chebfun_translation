"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/adchebfun/test_innerProduct.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
adchebfun = LazySymbol('chebfun_target.translated.adchebfun._class', 'adchebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_innerProduct() -> Any:
    pass_ = ml.ml_empty()
    pass_ = ml.zeros(3, 5)
    tolOrder = 1e-2
    tolDiff = 1e-14
    func = (lambda *_a: ml.ml_dispatch('innerProduct', *_a))
    _out_0, _out_1 = ml.ml_call_nargout(2, adchebfun.valueTestingBinary, func)
    err = _out_0
    lin = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_lt(err, tolDiff), 1, ml.ML_COLON)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, adchebfun.taylorTestingBinary, func)
    order1 = _out_0
    order2 = _out_1
    nDiff2 = _out_2
    linearOpResults = ml.ml_and(ml.ml_lt(ml.ml_sub(ml.max(ml.abs(ml.ml_get(order1, ml.ML_COLON, ml.ml_colon(2, ml.ml_end(order1, 1, 2))))), 1), tolOrder), ml.ml_lt(ml.max(ml.abs(ml.ml_get(nDiff2, ml.ML_COLON, ml.ml_colon(2, ml.ml_end(nDiff2, 1, 2))))), tolDiff))
    nonlinearOpResults = (ml.ml_bool(ml.ml_lt(ml.max(ml.abs(ml.ml_sub(ml.ml_get(order1, ml.ML_COLON, 1), 1))), tolOrder)) and ml.ml_bool(ml.ml_lt(ml.max(ml.abs(ml.ml_sub(ml.ml_get(order2, ml.ML_COLON, 1), 2))), tolOrder)))
    pass_ = ml.ml_set(pass_, ml.ml_horzcat(nonlinearOpResults, linearOpResults), 2, ml.ML_COLON)
    pass_ = ml.ml_set(pass_, ml.ml_eq(lin, ml.ml_horzcat(0, 1, 1, 1, 1)), 3, ml.ML_COLON)
    return pass_
