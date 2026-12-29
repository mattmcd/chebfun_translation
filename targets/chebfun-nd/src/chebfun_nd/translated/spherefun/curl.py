"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefun/curl.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')
spherefunv = LazySymbol('chebfun_nd.translated.spherefunv._class', 'spherefunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def curl(f: Any = _UNSET) -> Any:
    G = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        G = spherefunv()
        return G
    F = ml.ml_dispatch('gradient', f)
    Fc = ml.ml_getfield(F, 'components')
    x = spherefun(ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'), ml.ml_getfield(f, 'domain'))
    y = spherefun(ml.ml_anon((lambda x, y, z: y), '@(x,y,z)y'), ml.ml_getfield(f, 'domain'))
    z = spherefun(ml.ml_anon((lambda x, y, z: z), '@(x,y,z)z'), ml.ml_getfield(f, 'domain'))
    gx = ml.ml_add(ml.ml_times(ml.ml_neg(z), ml.ml_cell_get(Fc, 2)), ml.ml_times(y, ml.ml_cell_get(Fc, 3)))
    gy = ml.ml_sub(ml.ml_times(z, ml.ml_cell_get(Fc, 1)), ml.ml_times(x, ml.ml_cell_get(Fc, 3)))
    gz = ml.ml_add(ml.ml_times(ml.ml_neg(y), ml.ml_cell_get(Fc, 1)), ml.ml_times(x, ml.ml_cell_get(Fc, 2)))
    G = spherefunv(gx, gy, gz)
    return G
