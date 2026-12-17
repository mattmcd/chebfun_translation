"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/adchebfun/test_bessel.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
adchebfun = LazySymbol('chebfun_target.translated.adchebfun._class', 'adchebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_bessel() -> Any:
    pass_ = ml.ml_empty()
    besselj1 = (lambda f: ml.besselj(1, f))
    besselj25 = (lambda f: ml.besselj(2.5, f))
    funcList = ml.ml_cell((besselj1, besselj25))
    pass_ = adchebfun.testUnary(funcList)
    return pass_
