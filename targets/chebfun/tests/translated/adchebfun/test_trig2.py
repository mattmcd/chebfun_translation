"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/adchebfun/test_trig2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
adchebfun = LazySymbol('chebfun_target.translated.adchebfun._class', 'adchebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_trig2() -> Any:
    pass_ = ml.ml_empty()
    funcList = ml.ml_cell((ml.acsch, ml.asec, ml.asecd, ml.asech, ml.asin, ml.asind, ml.asinh, ml.atan))
    pass_ = adchebfun.testUnary(funcList)
    return pass_
