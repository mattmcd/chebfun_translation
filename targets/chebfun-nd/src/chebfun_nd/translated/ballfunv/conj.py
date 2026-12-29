"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfunv/conj.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfunv = LazySymbol('chebfun_nd.translated.ballfunv._class', 'ballfunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def conj(v: Any = _UNSET) -> Any:
    if ml.ml_bool(ml.isempty(v)):
        return v
    v = ballfunv(ml.conj(ml.ml_cell_get(ml.ml_getfield(v, 'comp', False), 1)), ml.conj(ml.ml_cell_get(ml.ml_getfield(v, 'comp', False), 2)), ml.conj(ml.ml_cell_get(ml.ml_getfield(v, 'comp', False), 3)))
    return v
