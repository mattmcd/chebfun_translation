"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/adchebfun/test_norm.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
adchebfun = LazySymbol('chebfun_target.translated.adchebfun._class', 'adchebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_norm() -> Any:
    pass_ = ml.ml_empty()
    normFun1 = (lambda u: ml.norm(u, 2))
    normFun2 = (lambda u: ml.ml_power(ml.norm(u, 2), 2))
    normFun3 = (lambda u: ml.ml_rdivide(1, ml.norm(u, 2)))
    normFun4 = (lambda u: ml.ml_rdivide(1, ml.ml_power(ml.norm(u, 2), 2)))
    normFun5 = (lambda u: ml.ml_add(ml.norm(u, 2), ml.norm(ml.diff(u))))
    normFun5 = (lambda u: ml.ml_add(ml.ml_power(ml.norm(u, 2), 2), ml.ml_power(ml.norm(ml.diff(u)), 3)))
    funcList = ml.ml_cell((normFun1, normFun2, normFun3, normFun4, normFun5))
    pass_ = adchebfun.testUnary(funcList)
    return pass_
