"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@bndfun/changeMap.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
mapping = LazySymbol('chebfun_target.translated.mapping._class', 'mapping')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def changeMap(f: Any = _UNSET, newdom: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    f = ml.ml_setfield(f, 'mapping', mapping.linear(newdom))
    f = ml.ml_setfield(f, 'domain', newdom)
    return f
