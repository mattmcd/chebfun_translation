"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2v/rdivide.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2v = LazySymbol('chebfun_nd.translated.chebfun2v._class', 'chebfun2v')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def rdivide(F: Any = _UNSET, G: Any = _UNSET) -> Any:
    if F is not _UNSET:
        F = ml.ml_copy(F)
    if G is not _UNSET:
        G = ml.ml_copy(G)
    H = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.isempty(F)) or ml.ml_bool(ml.isempty(G)))):
        F = chebfun2v()
        return F
    if ml.ml_bool((ml.ml_bool(ml.isa(F, 'chebfun2v')) and ml.ml_bool(ml.isa(G, 'chebfun2v')))):
        nF = ml.ml_getfield(F, 'nComponents')
        nG = ml.ml_getfield(F, 'nComponents')
        if ml.ml_bool(ml.ml_ne(nF, nG)):
            ml.error('CHEBFUN:CHEBFUN2V:rdivide:dim', 'Dimension mismatch.')
        for jj in ml.ml_iter(ml.ml_colon(1, nF)):
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(F, 'components'), ml.ml_rdivide(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), jj), ml.ml_cell_get(ml.ml_getfield(G, 'components', False), jj)), jj)
            F = ml.ml_setfield(F, 'components', _nested_tmp)
    elif ml.ml_bool((ml.ml_bool(ml.isa(F, 'chebfun2v')) and ml.ml_bool((ml.ml_bool(ml.isa(G, 'chebfun2')) or ml.ml_bool(ml.isa(G, 'double')))))):
        nF = ml.ml_getfield(F, 'nComponents')
        for jj in ml.ml_iter(ml.ml_colon(1, nF)):
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(F, 'components'), ml.ml_rdivide(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), jj), G), jj)
            F = ml.ml_setfield(F, 'components', _nested_tmp)
    elif ml.ml_bool((ml.ml_bool(ml.isa(G, 'chebfun2v')) and ml.ml_bool((ml.ml_bool(ml.isa(F, 'chebfun2')) or ml.ml_bool(ml.isa(F, 'double')))))):
        H = G
        nG = ml.ml_getfield(G, 'nComponents')
        for jj in ml.ml_iter(ml.ml_colon(1, nG)):
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(H, 'components'), ml.ml_rdivide(F, ml.ml_cell_get(ml.ml_getfield(H, 'components', False), jj)), jj)
            H = ml.ml_setfield(H, 'components', _nested_tmp)
        F = H
    else:
        ml.error('CHEBFUN:CHEBFUN2V:rdivide:inputs', 'Unrecognized input arguments.')
    return F
