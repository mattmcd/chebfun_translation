"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/adchebfun/test_trig4.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
adchebfun = LazySymbol('chebfun_target.translated.adchebfun._class', 'adchebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_trig4() -> Any:
    pass_ = ml.ml_empty()
    funcList = ml.ml_cell((ml.csch, ml.sec, ml.secd, ml.sech, ml.sin, (lambda *_a: ml.ml_dispatch('sinc', *_a)), ml.sind, ml.sinh, ml.tan, ml.tand, ml.tanh))
    pass_ = adchebfun.testUnary(funcList)
    return pass_
