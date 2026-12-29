"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2v/laplacian.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2v = LazySymbol('chebfun_nd.translated.chebfun2v._class', 'chebfun2v')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def laplacian(F: Any = _UNSET) -> Any:
    L = ml.ml_empty()
    if ml.ml_bool(ml.isempty(F)):
        L = chebfun2v()
        return L
    L = ml.ml_add(ml.diff(F, 2, 1), ml.diff(F, 2, 2))
    return L
