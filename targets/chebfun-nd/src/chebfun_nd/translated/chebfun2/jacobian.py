"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2/jacobian.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2v = LazySymbol('chebfun_nd.translated.chebfun2v._class', 'chebfun2v')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def jacobian(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    J = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.isempty(f)) or ml.ml_bool(ml.isempty(g)))):
        J = ml.ml_empty()
        return J
    J = ml.ml_dispatch('jacobian', chebfun2v(ml.ml_cell((f, g))))
    return J
