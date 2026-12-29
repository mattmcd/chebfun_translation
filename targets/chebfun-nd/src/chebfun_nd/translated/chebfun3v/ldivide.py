"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3v/ldivide.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3v = LazySymbol('chebfun_nd.translated.chebfun3v._class', 'chebfun3v')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def ldivide(F: Any = _UNSET, G: Any = _UNSET) -> Any:
    if F is not _UNSET:
        F = ml.ml_copy(F)
    if G is not _UNSET:
        G = ml.ml_copy(G)
    H = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.isempty(F)) or ml.ml_bool(ml.isempty(G)))):
        H = chebfun3v()
        return H
    if ml.ml_bool((ml.ml_bool(ml.isa(F, 'double')) or ml.ml_bool(ml.isa(F, 'chebfun3')))):
        nG = ml.ml_getfield(G, 'nComponents')
        Gc = ml.ml_getfield(G, 'components')
        H = G
        for j in ml.ml_iter(ml.ml_colon(1, nG)):
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(H, 'components'), ml.ml_ldivide(F, ml.ml_cell_get(Gc, j)), j)
            H = ml.ml_setfield(H, 'components', _nested_tmp)
    elif ml.ml_bool((ml.ml_bool(ml.isa(G, 'double')) or ml.ml_bool(ml.isa(G, 'chebfun3')))):
        nF = ml.ml_getfield(F, 'nComponents')
        Fc = ml.ml_getfield(F, 'components')
        H = F
        for j in ml.ml_iter(ml.ml_colon(1, nF)):
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(H, 'components'), ml.ml_ldivide(ml.ml_cell_get(Fc, j), G), j)
            H = ml.ml_setfield(H, 'components', _nested_tmp)
    else:
        nF = ml.ml_getfield(F, 'nComponents')
        nG = ml.ml_getfield(G, 'nComponents')
        if ml.ml_bool(ml.ml_ne(nF, nG)):
            ml.error('CHEBFUN:CHEBFUN3V:ldivide:dimensionMismatch', 'CHEBFUN3V do not have the same number of components.')
        H = F
        for j in ml.ml_iter(ml.ml_colon(1, nF)):
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(H, 'components'), ml.ml_ldivide(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), j), ml.ml_cell_get(ml.ml_getfield(G, 'components', False), j)), j)
            H = ml.ml_setfield(H, 'components', _nested_tmp)
    return H
