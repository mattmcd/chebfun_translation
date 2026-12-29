"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefunv/mtimes.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')
spherefunv = LazySymbol('chebfun_nd.translated.spherefunv._class', 'spherefunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mtimes(F: Any = _UNSET, G: Any = _UNSET) -> Any:
    if F is not _UNSET:
        F = ml.ml_copy(F)
    if G is not _UNSET:
        G = ml.ml_copy(G)
    store = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.isempty(F)) or ml.ml_bool(ml.isempty(G)))):
        F = spherefunv()
        return F
    if ml.ml_bool((ml.ml_bool(ml.isa(F, 'spherefunv')) and ml.ml_bool(ml.ml_not(ml.isa(G, 'spherefunv'))))):
        if ml.ml_bool(ml.ml_getfield(F, 'isTransposed')):
            F = ml.ml_mtimes(ml.ml_transpose(G), ml.ml_transpose(F))
            return F
    if ml.ml_bool((ml.ml_bool(ml.isa(G, 'spherefunv')) and ml.ml_bool(ml.ml_not(ml.isa(F, 'spherefunv'))))):
        if ml.ml_bool(ml.ml_getfield(G, 'isTransposed')):
            F = ml.ml_transpose(ml.ml_mtimes(ml.ml_transpose(G), ml.ml_transpose(F)))
            return F
    if ml.ml_bool(ml.isa(F, 'double')):
        if ml.ml_bool(ml.ml_eq(ml.numel(F), 1)):
            const = F
            F = G
            for j in ml.ml_iter(ml.ml_colon(1, 3)):
                _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(F, 'components'), ml.ml_mtimes(const, ml.ml_cell_get(ml.ml_getfield(F, 'components', False), j)), j)
                F = ml.ml_setfield(F, 'components', _nested_tmp)
        elif ml.ml_bool(ml.ml_eq(ml.size(F, 2), 3)):
            vec = F
            if ml.ml_bool(ml.ml_eq(ml.size(vec, 1), 1)):
                F = ml.ml_mtimes(ml.ml_get(vec, 1, 1), ml.ml_cell_get(ml.ml_getfield(G, 'components', False), 1))
                for jj in ml.ml_iter(ml.ml_colon(2, 3)):
                    F = ml.ml_add(F, ml.ml_mtimes(ml.ml_get(vec, 1, jj), ml.ml_cell_get(ml.ml_getfield(G, 'components', False), jj)))
            else:
                store = ml.ml_cell()
                for jj in ml.ml_iter(ml.ml_colon(1, ml.size(vec, 1))):
                    store = ml.ml_cell_set(store, ml.ml_mtimes(ml.ml_get(vec, jj, ml.ML_COLON), G), jj)
                F = spherefun(store)
        else:
            ml.error('SPHEREFUN:SPHEREFUNV:mtimes:double1', 'Dimension mismatch.')
    elif ml.ml_bool(ml.isa(G, 'double')):
        if ml.ml_bool(ml.ml_eq(ml.numel(G), 1)):
            F = ml.ml_mtimes(G, F)
        else:
            ml.error('SPHEREFUN:SPHEREFUNV:mtimes:double2', 'SPHEREFUNV and double size mismatch.')
    elif ml.ml_bool((ml.ml_bool(ml.isa(F, 'spherefunv')) and ml.ml_bool(ml.isa(G, 'spherefunv')))):
        if ml.ml_bool((ml.ml_bool(ml.ml_getfield(F, 'isTransposed')) and ml.ml_bool(ml.ml_not(ml.ml_getfield(G, 'isTransposed'))))):
            F = ml.dot(F, G)
        else:
            ml.error('SPHEREFUN:SPHEREFUNV:mtimes:sizes', 'Dimensions mismatch.')
    elif ml.ml_bool((ml.ml_bool(ml.isa(F, 'spherefunv')) and ml.ml_bool(ml.isa(G, 'spherefun')))):
        F = ml.ml_mtimes(G, F)
    else:
        ml.error('SPHEREFUN:SPHEREFUNV:mtimes:inputs', 'SPHEREFUNV can only mtimes to SPHEREFUNV or double')
    return F
