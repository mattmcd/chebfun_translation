"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/legcoeffs2legvals.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def legcoeffs2legvals(legcoeffs: Any = _UNSET) -> Any:
    legvals = ml.ml_empty()
    legvals = chebfun.dlt(legcoeffs)
    return legvals
