"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefunv/normal.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')
spherefunv = LazySymbol('chebfun_nd.translated.spherefunv._class', 'spherefunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def normal(F: Any = _UNSET) -> Any:
    N = ml.ml_empty()
    if ml.ml_bool(ml.ml_not(ml.isa(F, 'spherefunv'))):
        ml.error('SPHEREFUN:SPHEREFUNV:normal:type', 'Input must be a spherefunv.')
    if ml.ml_bool(ml.isempty(F)):
        N = spherefunv()
        return N
    Fc = ml.ml_getfield(F, 'components')
    dom = ml.ml_getfield(ml.ml_cell_get(Fc, 1), 'domain')
    x = spherefun(ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'), dom)
    y = spherefun(ml.ml_anon((lambda x, y, z: y), '@(x,y,z)y'), dom)
    z = spherefun(ml.ml_anon((lambda x, y, z: z), '@(x,y,z)z'), dom)
    N = spherefunv(x, y, z)
    if ml.ml_bool(ml.isempty(F)):
        return N
    f = ml.dot(F, N)
    N = ml.ml_times(N, f)
    return N
