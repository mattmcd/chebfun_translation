"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefunv/vorticity.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')
spherefunv = LazySymbol('chebfun_nd.translated.spherefunv._class', 'spherefunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def vorticity(F: Any = _UNSET) -> Any:
    V = ml.ml_empty()
    if ml.ml_bool(ml.isempty(F)):
        V = spherefun()
        return V
    Fc = ml.ml_getfield(F, 'components')
    dom = ml.ml_getfield(ml.ml_cell_get(Fc, 1), 'domain')
    V = ml.dot(spherefunv.unormal(dom), ml.ml_dispatch('curl', F))
    return V
