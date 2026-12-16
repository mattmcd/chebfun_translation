"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech1/bary.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
_root_bary = LazySymbol('chebfun_target.translated.bary', 'bary')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def bary(x: Any = _UNSET, fvals: Any = _UNSET) -> Any:
    fx = ml.ml_empty()
    n = ml.size(fvals, 1)
    xk = chebtech1.chebpts(n)
    vk = chebtech1.barywts(n)
    fx = _root_bary(x, fvals, xk, vk)
    return fx
