"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@unbndfun/changeMap.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
unbndfun = LazySymbol('chebfun_target.translated.unbndfun._class', 'unbndfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def changeMap(f: Any = _UNSET, newDom: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    f = ml.ml_setfield(f, 'mapping', unbndfun.createMap(newDom))
    f = ml.ml_setfield(f, 'domain', newDom)
    return f
