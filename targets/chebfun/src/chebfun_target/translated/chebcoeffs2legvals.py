"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/chebcoeffs2legvals.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def chebcoeffs2legvals(c_cheb: Any = _UNSET) -> Any:
    v_leg = ml.ml_empty()
    v_leg = chebfun.ndct(c_cheb)
    return v_leg
