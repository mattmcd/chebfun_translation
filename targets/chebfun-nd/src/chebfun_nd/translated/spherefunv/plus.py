"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefunv/plus.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spherefunv = LazySymbol('chebfun_nd.translated.spherefunv._class', 'spherefunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def plus(F: Any = _UNSET, G: Any = _UNSET) -> Any:
    if F is not _UNSET:
        F = ml.ml_copy(F)
    if ml.ml_bool((ml.ml_bool(ml.isempty(F)) or ml.ml_bool(ml.isempty(G)))):
        F = spherefunv()
        return F
    if ml.ml_bool(ml.ml_not(ml.isa(F, 'spherefunv'))):
        F = ml.ml_add(G, F)
        return F
    if ml.ml_bool(ml.isa(G, 'double')):
        if ml.ml_bool(ml.ml_eq(ml.numel(G), 1)):
            for jj in ml.ml_iter(ml.ml_colon(1, 3)):
                _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(F, 'components'), ml.ml_add(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), jj), G), jj)
                F = ml.ml_setfield(F, 'components', _nested_tmp)
        elif ml.ml_bool(ml.ml_eq(ml.numel(G), 3)):
            for jj in ml.ml_iter(ml.ml_colon(1, 3)):
                _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(F, 'components'), ml.ml_add(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), jj), ml.ml_get(G, jj)), jj)
                F = ml.ml_setfield(F, 'components', _nested_tmp)
        else:
            ml.error('SPHEREFUN:SPHEREFUNV:plus:doubleSize', 'Dimension mismatch.')
    elif ml.ml_bool(ml.isa(G, 'spherefun')):
        for jj in ml.ml_iter(ml.ml_colon(1, 3)):
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(F, 'components'), ml.ml_add(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), jj), G), jj)
            F = ml.ml_setfield(F, 'components', _nested_tmp)
    elif ml.ml_bool(ml.isa(G, 'spherefunv')):
        if ml.ml_bool(ml.ml_ne(ml.ml_getfield(G, 'isTransposed'), ml.ml_getfield(F, 'isTransposed'))):
            ml.error('SPHEREFUN:SPHEREFUNV:plus:transposed', 'Dimension mismatch.')
        for jj in ml.ml_iter(ml.ml_colon(1, 3)):
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(F, 'components'), ml.ml_add(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), jj), ml.ml_cell_get(ml.ml_getfield(G, 'components', False), jj)), jj)
            F = ml.ml_setfield(F, 'components', _nested_tmp)
    else:
        ml.error('SPHEREFUN:SPHEREFUNV:plus:type', 'Unrecongized input arguments.')
    return F
