"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfun/flipxy.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def flipxy(f: Any = _UNSET) -> Any:
    g = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        g = diskfun()
        return g
    g = ml.ml_dispatch('rotate', f, ml.ml_mrdivide(ml.ml_neg(ml.pi), 4))
    g = ml.ml_setfield(g, 'rows', ml.flipud(ml.ml_getfield(g, 'rows')))
    g = ml.ml_dispatch('rotate', g, ml.ml_mrdivide(ml.pi, 4))
    return g
