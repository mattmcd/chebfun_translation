"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/adchebfun/test_fevalJump.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
adchebfun = LazySymbol('chebfun_target.translated.adchebfun._class', 'adchebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_fevalJump() -> Any:
    pass_ = ml.ml_empty()
    fevalFun = (lambda u: ml.feval(u, 0.3))
    jumpFun = (lambda u: ml.ml_dispatch('jump', u, 0.5, ml.ml_neg(1)))
    funcList = ml.ml_cell((fevalFun, jumpFun))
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
        if ml.ml_bool(ml.ml_ne(k, 2)):
            pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.max(ml.abs(ml.ml_sub(order1, 1))), tolOrder)) and ml.ml_bool(ml.ml_lt(ml.max(ml.abs(nDiff2)), tolDiff))), 2, k)
        else:
            pass_ = ml.ml_set(pass_, ml.ml_not(ml.any(nDiff2)), 2, 2)
        pass_ = ml.ml_set(pass_, ml.ml_eq(lin, 1), 3, k)
    return pass_
