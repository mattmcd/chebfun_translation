"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3v/plus.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3v = LazySymbol('chebfun_nd.translated.chebfun3v._class', 'chebfun3v')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def plus(F: Any = _UNSET, G: Any = _UNSET) -> Any:
    if F is not _UNSET:
        F = ml.ml_copy(F)
    if ml.ml_bool((ml.ml_bool(ml.isempty(F)) or ml.ml_bool(ml.isempty(G)))):
        F = chebfun3v()
        return F
    if ml.ml_bool(ml.ml_not(ml.isa(F, 'chebfun3v'))):
        F = ml.ml_add(G, F)
        return F
    nF = ml.ml_getfield(F, 'nComponents')
    if ml.ml_bool(ml.isa(G, 'double')):
        if ml.ml_bool(ml.ml_eq(ml.numel(G), 1)):
            for jj in ml.ml_iter(ml.ml_colon(1, nF)):
                _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(F, 'components'), ml.ml_add(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), jj), G), jj)
                F = ml.ml_setfield(F, 'components', _nested_tmp)
        elif ml.ml_bool(ml.ml_eq(ml.numel(G), nF)):
            for jj in ml.ml_iter(ml.ml_colon(1, nF)):
                _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(F, 'components'), ml.ml_add(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), jj), ml.ml_get(G, jj)), jj)
                F = ml.ml_setfield(F, 'components', _nested_tmp)
        else:
            ml.error('CHEBFUN:CHEBFUN3V:plus:doubleSize', 'Dimension mismatch.')
    elif ml.ml_bool(ml.isa(G, 'chebfun3')):
        for jj in ml.ml_iter(ml.ml_colon(1, nF)):
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(F, 'components'), ml.ml_add(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), jj), G), jj)
            F = ml.ml_setfield(F, 'components', _nested_tmp)
    elif ml.ml_bool(ml.isa(G, 'chebfun3v')):
        nG = ml.ml_getfield(G, 'nComponents')
        if ml.ml_bool(ml.ml_ne(nG, nF)):
            ml.error('CHEBFUN:CHEBFUN3V:plus:components', 'The chebfun3v objects do not have the same number of components.')
        if ml.ml_bool(ml.ml_ne(ml.ml_getfield(G, 'isTransposed'), ml.ml_getfield(F, 'isTransposed'))):
            ml.error('CHEBFUN:CHEBFUN3V:plus:transposed', 'Dimension mismatch.')
        for jj in ml.ml_iter(ml.ml_colon(1, nF)):
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(F, 'components'), ml.ml_add(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), jj), ml.ml_cell_get(ml.ml_getfield(G, 'components', False), jj)), jj)
            F = ml.ml_setfield(F, 'components', _nested_tmp)
    else:
        ml.error('CHEBFUN:CHEBFUN3V:plus:type', 'Unrecongized input arguments')
    return F
