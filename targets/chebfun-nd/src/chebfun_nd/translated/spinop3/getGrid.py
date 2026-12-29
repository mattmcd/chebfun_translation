"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spinop3/getGrid.m via matlab-backends (NumPy)."""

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
    yy = trigpts(N, ml.ml_get(dom, ml.ml_colon(3, 4)))
    zz = trigpts(N, ml.ml_get(dom, ml.ml_colon(5, 6)))
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.meshgrid, xx, yy, zz)
    xx = _out_0
    yy = _out_1
    zz = _out_2
    grid = ml.ml_cell((xx,), (yy,), (zz,))
    return grid
