"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2v/divergence.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def divergence(F: Any = _UNSET) -> Any:
    f = ml.ml_empty()
    if ml.ml_bool(ml.isempty(F)):
        f = chebfun2()
        return f
    Fc = ml.ml_getfield(F, 'components')
    f = ml.ml_add(ml.diff(ml.ml_cell_get(Fc, 1), 1, 2), ml.diff(ml.ml_cell_get(Fc, 2), 1, 1))
    return f
