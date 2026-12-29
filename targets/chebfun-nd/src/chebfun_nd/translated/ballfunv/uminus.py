"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfunv/uminus.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfunv = LazySymbol('chebfun_nd.translated.ballfunv._class', 'ballfunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def uminus(f: Any = _UNSET) -> Any:
    g = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        g = ballfunv()
        return g
    F = ml.ml_getfield(f, 'comp')
    g = ml.ml_vertcat(ml.ml_neg(ml.ml_cell_get(F, 1)), ml.ml_neg(ml.ml_cell_get(F, 2)), ml.ml_neg(ml.ml_cell_get(F, 3)))
    return g
