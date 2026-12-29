"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefunv/rdivide.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spherefunv = LazySymbol('chebfun_nd.translated.spherefunv._class', 'spherefunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def rdivide(F: Any = _UNSET, G: Any = _UNSET) -> Any:
    if F is not _UNSET:
        F = ml.ml_copy(F)
    if G is not _UNSET:
        G = ml.ml_copy(G)
    H = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.isempty(F)) or ml.ml_bool(ml.isempty(G)))):
        F = spherefunv()
        return F
    if ml.ml_bool((ml.ml_bool(ml.isa(F, 'spherefunv')) and ml.ml_bool(ml.isa(G, 'spherefunv')))):
        for jj in ml.ml_iter(ml.ml_colon(1, 3)):
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(F, 'components'), ml.ml_rdivide(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), jj), ml.ml_cell_get(ml.ml_getfield(G, 'components', False), jj)), jj)
            F = ml.ml_setfield(F, 'components', _nested_tmp)
    elif ml.ml_bool((ml.ml_bool(ml.isa(F, 'spherefunv')) and ml.ml_bool((ml.ml_bool(ml.isa(G, 'spherefun')) or ml.ml_bool(ml.isa(G, 'double')))))):
        for jj in ml.ml_iter(ml.ml_colon(1, 3)):
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(F, 'components'), ml.ml_rdivide(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), jj), G), jj)
            F = ml.ml_setfield(F, 'components', _nested_tmp)
    elif ml.ml_bool((ml.ml_bool(ml.isa(G, 'spherefunv')) and ml.ml_bool((ml.ml_bool(ml.isa(F, 'spherefun')) or ml.ml_bool(ml.isa(F, 'double')))))):
        H = G
        for jj in ml.ml_iter(ml.ml_colon(1, 3)):
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(H, 'components'), ml.ml_rdivide(F, ml.ml_cell_get(ml.ml_getfield(H, 'components', False), jj)), jj)
            H = ml.ml_setfield(H, 'components', _nested_tmp)
        F = H
    else:
        ml.error('SPHEREFUN:SPHEREFUNV:rdivide:inputs', 'Unrecognized input arguments.')
    return F
