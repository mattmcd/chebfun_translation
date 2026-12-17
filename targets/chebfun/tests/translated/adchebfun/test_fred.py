"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/adchebfun/test_fred.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
adchebfun = LazySymbol('chebfun_target.translated.adchebfun._class', 'adchebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_fred() -> Any:
    pass_ = ml.ml_empty()
    K = (lambda s, t: ml.exp(ml.ml_neg(ml.ml_power(ml.ml_sub(s, t), 2))))
    func = (lambda K=K: (lambda u: ml.ml_dispatch('fred', K, u)))()
    tolOrder = 1e-2
    tolDiff = 1e-12
    pass_ = ml.zeros(1, ml.numel(func))
    _out_0, _out_1 = ml.ml_call_nargout(2, adchebfun.valueTesting, func)
    err = _out_0
    lin = _out_1
    pass_ = ml.ml_set(pass_, ml.ml_eq(err, 0), 1)
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, adchebfun.taylorTesting, func, 2)
    order1 = _out_0
    order2 = _out_1
    nDiff2 = _out_2
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.max(ml.abs(ml.ml_sub(order1, 1))), tolOrder)) and ml.ml_bool(ml.ml_lt(ml.max(ml.abs(nDiff2)), tolDiff))), 2)
    pass_ = ml.ml_set(pass_, ml.ml_eq(lin, 1), 3)
    return pass_
