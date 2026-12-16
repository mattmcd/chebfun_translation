"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/legvals2chebcoeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
leg2cheb = LazySymbol('chebfun_target.translated.leg2cheb', 'leg2cheb')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def legvals2chebcoeffs(v_leg: Any = _UNSET) -> Any:
    c_cheb = ml.ml_empty()
    c_leg = chebfun.idlt(v_leg)
    c_cheb = leg2cheb(c_leg)
    return c_cheb
