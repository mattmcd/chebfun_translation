"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2v/power.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2v = LazySymbol('chebfun_nd.translated.chebfun2v._class', 'chebfun2v')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def power(F: Any = _UNSET, G: Any = _UNSET) -> Any:
    if F is not _UNSET:
        F = ml.ml_copy(F)
    if G is not _UNSET:
        G = ml.ml_copy(G)
    if ml.ml_bool((ml.ml_bool(ml.isempty(F)) or ml.ml_bool(ml.isempty(G)))):
        F = chebfun2v()
        return F
    if ml.ml_bool(ml.isa(F, 'double')):
        if ml.ml_bool(ml.ml_eq(ml.numel(F), 1)):
            scalar = F
            F = G
            for jj in ml.ml_iter(ml.ml_colon(1, ml.ml_getfield(F, 'nComponents'))):
                _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(F, 'components'), ml.ml_power(scalar, ml.ml_cell_get(ml.ml_getfield(G, 'components', False), jj)), jj)
                F = ml.ml_setfield(F, 'components', _nested_tmp)
        else:
            ml.error('CHEBFUN:CHEBFUN2V:power:double', 'Dimension mismatch.')
    elif ml.ml_bool(ml.isa(G, 'double')):
        if ml.ml_bool(ml.ml_eq(ml.numel(G), 1)):
            scalar = G
            for jj in ml.ml_iter(ml.ml_colon(1, ml.ml_getfield(F, 'nComponents'))):
                _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(F, 'components'), ml.ml_power(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), jj), scalar), jj)
                F = ml.ml_setfield(F, 'components', _nested_tmp)
        else:
            ml.error('CHEBFUN:CHEBFUN2V:power:double', 'CHEBFUN2V and double size mismatch.')
    elif ml.ml_bool((ml.ml_bool(ml.isa(F, 'chebfun2v')) and ml.ml_bool(ml.isa(G, 'chebfun2v')))):
        ml.error('CHEBFUN:CHEBFUN2V:power:size', 'CHEBFUN2V dimension mismatch.')
    else:
        ml.error('CHEBFUN:CHEBFUN2V:power:inputs', 'Unrecognized input arguments.')
    return F
