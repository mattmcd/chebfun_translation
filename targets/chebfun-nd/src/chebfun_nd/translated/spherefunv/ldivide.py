"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefunv/ldivide.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spherefunv = LazySymbol('chebfun_nd.translated.spherefunv._class', 'spherefunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def ldivide(F: Any = _UNSET, G: Any = _UNSET) -> Any:
    if F is not _UNSET:
        F = ml.ml_copy(F)
    if G is not _UNSET:
        G = ml.ml_copy(G)
    H = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.isempty(F)) or ml.ml_bool(ml.isempty(G)))):
        H = spherefunv()
        return H
    if ml.ml_bool(ml.isa(F, 'double')):
        Gc = ml.ml_getfield(G, 'components')
        H = G
        for j in ml.ml_iter(ml.ml_colon(1, 3)):
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(H, 'components'), ml.ml_ldivide(F, ml.ml_cell_get(Gc, j)), j)
            H = ml.ml_setfield(H, 'components', _nested_tmp)
    elif ml.ml_bool(ml.isa(G, 'double')):
        Fc = ml.ml_getfield(F, 'components')
        H = F
        for j in ml.ml_iter(ml.ml_colon(1, 3)):
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(H, 'components'), ml.ml_ldivide(ml.ml_cell_get(Fc, j), G), j)
            H = ml.ml_setfield(H, 'components', _nested_tmp)
    else:
        H = F
        for j in ml.ml_iter(ml.ml_colon(1, 3)):
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(H, 'components'), ml.ml_ldivide(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), j), ml.ml_cell_get(ml.ml_getfield(G, 'components', False), j)), j)
            H = ml.ml_setfield(H, 'components', _nested_tmp)
    return H
