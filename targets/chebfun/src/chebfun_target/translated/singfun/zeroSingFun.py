"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@singfun/zeroSingFun.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
singfun = LazySymbol('chebfun_target.translated.singfun._class', 'singfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def zeroSingFun() -> Any:
    s = ml.ml_empty()
    s = singfun()
    s = ml.ml_setfield(s, 'smoothPart', singfun.constructSmoothPart(0, ml.ml_empty(), ml.ml_empty()))
    s = ml.ml_setfield(s, 'exponents', ml.ml_horzcat(0, 0))
    return s
