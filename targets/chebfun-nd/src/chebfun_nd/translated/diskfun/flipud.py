"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfun/flipud.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def flipud(g: Any = _UNSET) -> Any:
    if g is not _UNSET:
        g = ml.ml_copy(g)
    f = ml.ml_empty()
    if ml.ml_bool(ml.isempty(g)):
        f = diskfun()
        return f
    f = g
    f = ml.ml_setfield(f, 'rows', ml.flipud(ml.ml_getfield(g, 'rows')))
    return f
