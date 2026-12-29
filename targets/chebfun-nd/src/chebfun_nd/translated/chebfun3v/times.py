"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3v/times.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3v = LazySymbol('chebfun_nd.translated.chebfun3v._class', 'chebfun3v')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def times(F: Any = _UNSET, G: Any = _UNSET) -> Any:
    if F is not _UNSET:
        F = ml.ml_copy(F)
    if ml.ml_bool((ml.ml_bool(ml.isempty(F)) or ml.ml_bool(ml.isempty(G)))):
        F = chebfun3v()
        return F
    if ml.ml_bool(ml.ml_not(ml.isa(F, 'chebfun3v'))):
        F = ml.ml_times(G, F)
        return F
    nF = ml.ml_getfield(F, 'nComponents')
    if ml.ml_bool(ml.isa(G, 'double')):
        if ml.ml_bool(ml.ml_eq(ml.numel(G), 1)):
            scalar = G
            for jj in ml.ml_iter(ml.ml_colon(1, nF)):
                _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(F, 'components'), ml.ml_times(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), jj), scalar), jj)
                F = ml.ml_setfield(F, 'components', _nested_tmp)
        elif ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.size(G, 1), nF)) or ml.ml_bool((ml.ml_bool(ml.ml_getfield(F, 'isTransposed')) and ml.ml_bool(ml.ml_eq(ml.size(G, 2), nF)))))):
            for jj in ml.ml_iter(ml.ml_colon(1, nF)):
                _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(F, 'components'), ml.ml_times(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), jj), ml.ml_get(G, jj)), jj)
                F = ml.ml_setfield(F, 'components', _nested_tmp)
        else:
            ml.error('CHEBFUN:CHEBFUN3V:times:double', 'CHEBFUN3V and double size mismatch.')
    elif ml.ml_bool(ml.isa(G, 'chebfun3v')):
        nG = ml.ml_getfield(G, 'nComponents')
        if ml.ml_bool(ml.ml_ne(nF, nG)):
            ml.error('CHEBFUN:CHEBFUN3V:times:numel', 'CHEBFUN3V components mismatch.')
        for jj in ml.ml_iter(ml.ml_colon(1, nF)):
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(F, 'components'), ml.ml_times(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), jj), ml.ml_cell_get(ml.ml_getfield(G, 'components', False), jj)), jj)
            F = ml.ml_setfield(F, 'components', _nested_tmp)
    elif ml.ml_bool(ml.isa(G, 'chebfun3')):
        for jj in ml.ml_iter(ml.ml_colon(1, nF)):
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(F, 'components'), ml.ml_times(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), jj), G), jj)
            F = ml.ml_setfield(F, 'components', _nested_tmp)
    else:
        ml.error('CHEBFUN:CHEBFUN3V:times:inputs', 'Unrecognized input arguments.')
    return F
