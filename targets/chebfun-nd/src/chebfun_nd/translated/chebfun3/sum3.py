"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/sum3.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def sum3(f: Any = _UNSET) -> Any:
    I = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        I = ml.ml_empty()
        return I
    I = chebfun3.txm(chebfun3.txm(chebfun3.txm(ml.ml_getfield(f, 'core'), ml.sum(ml.ml_getfield(f, 'cols')), 1), ml.sum(ml.ml_getfield(f, 'rows')), 2), ml.sum(ml.ml_getfield(f, 'tubes')), 3)
    return I
