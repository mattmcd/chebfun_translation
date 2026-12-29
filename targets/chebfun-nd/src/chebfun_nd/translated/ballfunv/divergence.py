"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfunv/divergence.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def divergence(v: Any = _UNSET) -> Any:
    f = ml.ml_empty()
    if ml.ml_bool(ml.isempty(v)):
        f = ballfun()
        return f
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_cell_get, ml.ml_getfield(v, 'comp', False), ml.ML_COLON)
    Vx = _out_0
    Vy = _out_1
    Vz = _out_2
    f = ml.ml_add(ml.ml_add(ml.diff(Vx, 1), ml.diff(Vy, 2)), ml.diff(Vz, 3))
    return f
