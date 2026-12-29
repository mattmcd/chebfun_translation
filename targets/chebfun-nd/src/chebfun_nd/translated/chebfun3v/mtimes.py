"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3v/mtimes.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3v = LazySymbol('chebfun_nd.translated.chebfun3v._class', 'chebfun3v')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mtimes(F: Any = _UNSET, G: Any = _UNSET) -> Any:
    if F is not _UNSET:
        F = ml.ml_copy(F)
    if G is not _UNSET:
        G = ml.ml_copy(G)
    store = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.isempty(F)) or ml.ml_bool(ml.isempty(G)))):
        F = chebfun3v()
        return F
    if ml.ml_bool((ml.ml_bool(ml.isa(F, 'chebfun3v')) and ml.ml_bool(ml.ml_not(ml.isa(G, 'chebfun3v'))))):
        if ml.ml_bool(ml.ml_getfield(F, 'isTransposed')):
            F = ml.ml_transpose(ml.ml_mtimes(ml.ml_transpose(G), ml.ml_transpose(F)))
            return F
    if ml.ml_bool((ml.ml_bool(ml.isa(G, 'chebfun3v')) and ml.ml_bool(ml.ml_not(ml.isa(F, 'chebfun3v'))))):
        if ml.ml_bool(ml.ml_getfield(G, 'isTransposed')):
            F = ml.ml_transpose(ml.ml_mtimes(ml.ml_transpose(G), ml.ml_transpose(F)))
            return F
    if ml.ml_bool(ml.isa(F, 'double')):
        if ml.ml_bool(ml.ml_eq(ml.numel(F), 1)):
            const = F
            F = G
            for j in ml.ml_iter(ml.ml_colon(1, ml.ml_getfield(F, 'nComponents'))):
                _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(F, 'components'), ml.ml_mtimes(const, ml.ml_cell_get(ml.ml_getfield(F, 'components', False), j)), j)
                F = ml.ml_setfield(F, 'components', _nested_tmp)
        elif ml.ml_bool(ml.ml_eq(ml.size(F, 2), ml.ml_getfield(G, 'nComponents'))):
            vec = F
            nG = ml.ml_getfield(G, 'nComponents')
            if ml.ml_bool(ml.ml_eq(ml.size(vec, 1), 1)):
                F = ml.ml_mtimes(ml.ml_get(vec, 1, 1), ml.ml_cell_get(ml.ml_getfield(G, 'components', False), 1))
                for jj in ml.ml_iter(ml.ml_colon(2, nG)):
                    F = ml.ml_add(F, ml.ml_mtimes(ml.ml_get(vec, 1, jj), ml.ml_cell_get(ml.ml_getfield(G, 'components', False), jj)))
            else:
                store = ml.ml_cell()
                for jj in ml.ml_iter(ml.ml_colon(1, ml.size(vec, 1))):
                    store = ml.ml_cell_set(store, ml.ml_mtimes(ml.ml_get(vec, jj, ml.ML_COLON), G), jj)
                F = chebfun3v(store)
        else:
            ml.error('CHEBFUN:CHEBFUN3V:mtimes:double', 'Dimension mismatch.')
    elif ml.ml_bool(ml.isa(G, 'double')):
        if ml.ml_bool(ml.ml_eq(ml.numel(G), 1)):
            F = ml.ml_mtimes(G, F)
        else:
            ml.error('CHEBFUN:CHEBFUN3V:mtimes:double', 'CHEBFUN3V and double size mismatch.')
    elif ml.ml_bool((ml.ml_bool(ml.isa(F, 'chebfun3v')) and ml.ml_bool(ml.isa(G, 'chebfun3v')))):
        if ml.ml_bool((ml.ml_bool(ml.ml_getfield(F, 'isTransposed')) and ml.ml_bool(ml.ml_not(ml.ml_getfield(G, 'isTransposed'))))):
            F = ml.dot(F, G)
        else:
            ml.error('CHEBFUN:CHEBFUN3V:mtimes:sizes', 'Dimensions mismatch.')
    elif ml.ml_bool((ml.ml_bool(ml.isa(F, 'chebfun3v')) and ml.ml_bool(ml.isa(G, 'chebfun3')))):
        F = ml.ml_mtimes(G, F)
    else:
        ml.error('CHEBFUN:CHEBFUN3V:mtimes:inputs', 'CHEBFUN3V can only mtimes to CHEBFUN3V or double')
    return F
