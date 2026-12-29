"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfunv/imag.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfunv = LazySymbol('chebfun_nd.translated.ballfunv._class', 'ballfunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def imag(v: Any = _UNSET) -> Any:
    w = ml.ml_empty()
    if ml.ml_bool(ml.isempty(v)):
        w = ballfunv()
        return w
    V = ml.ml_getfield(v, 'comp')
    w = ml.ml_vertcat(ml.imag(ml.ml_cell_get(V, 1)), ml.imag(ml.ml_cell_get(V, 2)), ml.imag(ml.ml_cell_get(V, 3)))
    return w
