"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3v/power.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3v = LazySymbol('chebfun_nd.translated.chebfun3v._class', 'chebfun3v')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def power(F: Any = _UNSET, G: Any = _UNSET) -> Any:
    if F is not _UNSET:
        F = ml.ml_copy(F)
    if G is not _UNSET:
        G = ml.ml_copy(G)
    if ml.ml_bool((ml.ml_bool(ml.isempty(F)) or ml.ml_bool(ml.isempty(G)))):
        F = chebfun3v()
        return F
    if ml.ml_bool(ml.isa(F, 'double')):
        if ml.ml_bool(ml.ml_eq(ml.numel(F), 1)):
            scalar = F
            F = G
            for jj in ml.ml_iter(ml.ml_colon(1, ml.ml_getfield(F, 'nComponents'))):
                _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(F, 'components'), ml.ml_power(scalar, ml.ml_cell_get(ml.ml_getfield(G, 'components', False), jj)), jj)
                F = ml.ml_setfield(F, 'components', _nested_tmp)
        else:
            ml.error('CHEBFUN:CHEBFUN3V:power:double', 'Dimension mismatch.')
    elif ml.ml_bool(ml.isa(G, 'double')):
        if ml.ml_bool(ml.ml_eq(ml.numel(G), 1)):
            scalar = G
            for jj in ml.ml_iter(ml.ml_colon(1, ml.ml_getfield(F, 'nComponents'))):
                _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(F, 'components'), ml.ml_power(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), jj), scalar), jj)
                F = ml.ml_setfield(F, 'components', _nested_tmp)
        else:
            ml.error('CHEBFUN:CHEBFUN3V:power:double', 'CHEBFUN3V and double size mismatch.')
    elif ml.ml_bool((ml.ml_bool(ml.isa(F, 'chebfun3v')) and ml.ml_bool(ml.isa(G, 'chebfun3v')))):
        ml.error('CHEBFUN:CHEBFUN3V:power:size', 'CHEBFUN3V dimension mismatch.')
    else:
        ml.error('CHEBFUN:CHEBFUN3V:power:inputs', 'Unrecognized input arguments.')
    return F
