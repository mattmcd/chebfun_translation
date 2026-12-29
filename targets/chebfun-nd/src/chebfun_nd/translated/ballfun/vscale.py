"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfun/vscale.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def vscale(F: Any = _UNSET) -> Any:
    V = ml.ml_empty()
    if ml.ml_bool(ml.isempty(F)):
        V = ml.ml_empty()
        return V
    F = ballfun.coeffs2vals(ml.ml_dispatch('coeffs3', F, 65, 65, 65))
    V = ml.max(ml.abs(ml.ml_get(F, ml.ML_COLON)))
    return V
