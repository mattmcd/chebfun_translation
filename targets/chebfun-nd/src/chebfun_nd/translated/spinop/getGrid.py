"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spinop/getGrid.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
trigpts = LazySymbol('chebfun_target.translated.trigpts', 'trigpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def getGrid(_unused_0: Any = _UNSET, N: Any = _UNSET, dom: Any = _UNSET) -> Any:
    grid = ml.ml_empty()
    xx = trigpts(N, ml.ml_get(dom, ml.ml_colon(1, 2)))
    grid = ml.ml_cell((xx,))
    return grid
