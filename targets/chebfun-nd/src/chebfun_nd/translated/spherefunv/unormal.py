"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefunv/unormal.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')
spherefunv = LazySymbol('chebfun_nd.translated.spherefunv._class', 'spherefunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def unormal(dom: Any = _UNSET) -> Any:
    N = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.exist('dom', 'var'))) or ml.ml_bool(ml.isempty(dom)))):
        dom = ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi, 0, ml.pi)
    if ml.ml_bool(ml.ml_ne(ml.numel(dom), 4)):
        ml.error('SPHEREFUN:SPHEREFUNV:normal:domain', ml.ml_horzcat('Domain for the unit vector is incorrect.  It should be a ', 'double vector with 4 components.'))
    x = spherefun(ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'), dom)
    y = spherefun(ml.ml_anon((lambda x, y, z: y), '@(x,y,z)y'), dom)
    z = spherefun(ml.ml_anon((lambda x, y, z: z), '@(x,y,z)z'), dom)
    N = spherefunv(x, y, z)
    return N
