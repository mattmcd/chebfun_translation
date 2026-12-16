"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@bndfun/createMap.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
mapping = LazySymbol('chebfun_target.translated.mapping._class', 'mapping')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def createMap(ends: Any = _UNSET) -> Any:
    map = ml.ml_empty()
    map = mapping.linear(ends)
    return map
