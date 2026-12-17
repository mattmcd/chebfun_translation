"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/adchebfun/test_cumsumDiffSumMean.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
adchebfun = LazySymbol('chebfun_target.translated.adchebfun._class', 'adchebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_cumsumDiffSumMean() -> Any:
    pass_ = ml.ml_empty()
    funcList = ml.ml_cell((ml.diff, (lambda u: ml.diff(u, 2)), (lambda u: ml.diff(u, 4)), ml.sum, (lambda u: ml.sum(u, ml.ml_neg(0.25), 0.8)), ml.cumsum, (lambda u: ml.cumsum(u, 2)), ml.mean, (lambda u: ml.ml_dispatch('deriv', u, ml.ml_colon(0, 0.1, 0.01), 2))))
    tolOrder = 1e-2
    tolDiff = 1e-12
    pass_ = ml.zeros(2, ml.numel(funcList))
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(funcList))):
        _out_0, _out_1 = ml.ml_call_nargout(2, adchebfun.valueTesting, ml.ml_cell_get(funcList, k))
        err = _out_0
        lin = _out_1
        pass_ = ml.ml_set(pass_, ml.ml_eq(err, 0), 1, k)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, adchebfun.taylorTesting, ml.ml_cell_get(funcList, k))
        order1 = _out_0
        order2 = _out_1
        nDiff2 = _out_2
        pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.max(ml.abs(ml.ml_sub(order1, 1))), tolOrder)) and ml.ml_bool(ml.ml_lt(ml.max(ml.abs(nDiff2)), tolDiff))), 2, k)
        pass_ = ml.ml_set(pass_, ml.ml_eq(lin, 1), 3, k)
    return pass_
