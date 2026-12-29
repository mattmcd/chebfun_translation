"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfunv/curl.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfunv = LazySymbol('chebfun_nd.translated.ballfunv._class', 'ballfunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def curl(F: Any = _UNSET) -> Any:
    G = ml.ml_empty()
    if ml.ml_bool(ml.isempty(F)):
        G = ballfunv()
        return G
    Fc = ml.ml_getfield(F, 'comp')
    G = ml.ml_vertcat(ml.ml_sub(ml.diff(ml.ml_cell_get(Fc, 3), 2), ml.diff(ml.ml_cell_get(Fc, 2), 3)), ml.ml_sub(ml.diff(ml.ml_cell_get(Fc, 1), 3), ml.diff(ml.ml_cell_get(Fc, 3), 1)), ml.ml_sub(ml.diff(ml.ml_cell_get(Fc, 2), 1), ml.diff(ml.ml_cell_get(Fc, 1), 2)))
    return G
