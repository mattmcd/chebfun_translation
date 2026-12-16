"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigcolloc/toFunctionIn.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def toFunctionIn(disc: Any = _UNSET, values: Any = _UNSET) -> Any:
    f = ml.ml_empty()
    f = chebfun(values, ml.ml_getfield(disc, 'domain'), 'periodic')
    return f
