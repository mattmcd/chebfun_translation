"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfunv/power.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfunv = LazySymbol('chebfun_nd.translated.ballfunv._class', 'ballfunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def power(v: Any = _UNSET, n: Any = _UNSET) -> Any:
    w = ml.ml_empty()
    if ml.ml_bool(ml.isempty(v)):
        w = v
        return w
    V = ml.ml_getfield(v, 'comp')
    w = ballfunv(ml.ml_power(ml.ml_cell_get(V, 1), n), ml.ml_power(ml.ml_cell_get(V, 2), n), ml.ml_power(ml.ml_cell_get(V, 3), n))
    return w
