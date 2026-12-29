"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfunv/power.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
diskfunv = LazySymbol('chebfun_nd.translated.diskfunv._class', 'diskfunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def power(F: Any = _UNSET, G: Any = _UNSET) -> Any:
    if F is not _UNSET:
        F = ml.ml_copy(F)
    if G is not _UNSET:
        G = ml.ml_copy(G)
    if ml.ml_bool((ml.ml_bool(ml.isempty(F)) or ml.ml_bool(ml.isempty(G)))):
        F = diskfunv()
        return F
    if ml.ml_bool(ml.isa(F, 'double')):
        if ml.ml_bool(ml.ml_eq(ml.numel(F), 1)):
            scalar = F
            F = G
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(F, 'components'), ml.ml_power(scalar, ml.ml_cell_get(ml.ml_getfield(G, 'components', False), 1)), 1)
            F = ml.ml_setfield(F, 'components', _nested_tmp)
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(F, 'components'), ml.ml_power(scalar, ml.ml_cell_get(ml.ml_getfield(G, 'components', False), 2)), 2)
            F = ml.ml_setfield(F, 'components', _nested_tmp)
        else:
            ml.error('CHEBFUN:DISKFUNV:power:double', 'Dimension mismatch.')
    elif ml.ml_bool(ml.isa(G, 'double')):
        if ml.ml_bool(ml.ml_eq(ml.numel(G), 1)):
            scalar = G
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(F, 'components'), ml.ml_power(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), 1), scalar), 1)
            F = ml.ml_setfield(F, 'components', _nested_tmp)
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(F, 'components'), ml.ml_power(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), 2), scalar), 2)
            F = ml.ml_setfield(F, 'components', _nested_tmp)
        else:
            ml.error('CHEBFUN:DISKFUNV:power:double', 'DISKFUNV and scalar dimension mismatch.')
    elif ml.ml_bool((ml.ml_bool(ml.isa(F, 'diskfunv')) and ml.ml_bool(ml.isa(G, 'diskfunv')))):
        ml.error('CHEBFUN:DISKFUNV:power:size', 'DISKFUNV dimension mismatch.')
    else:
        ml.error('CHEBFUN:DISKFUNV:power:inputs', 'Unrecognized input arguments.')
    return F
