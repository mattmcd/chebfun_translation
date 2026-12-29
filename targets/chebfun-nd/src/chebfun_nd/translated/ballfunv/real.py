"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfunv/real.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfunv = LazySymbol('chebfun_nd.translated.ballfunv._class', 'ballfunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def real(v: Any = _UNSET) -> Any:
    w = ml.ml_empty()
    if ml.ml_bool(ml.isempty(v)):
        w = ballfunv()
        return w
    w = ballfunv(ml.real(ml.ml_cell_get(ml.ml_getfield(v, 'comp', False), 1)), ml.real(ml.ml_cell_get(ml.ml_getfield(v, 'comp', False), 2)), ml.real(ml.ml_cell_get(ml.ml_getfield(v, 'comp', False), 3)))
    return w
