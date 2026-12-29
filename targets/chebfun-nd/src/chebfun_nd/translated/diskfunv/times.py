"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfunv/times.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
diskfunv = LazySymbol('chebfun_nd.translated.diskfunv._class', 'diskfunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def times(F: Any = _UNSET, G: Any = _UNSET) -> Any:
    if F is not _UNSET:
        F = ml.ml_copy(F)
    if ml.ml_bool((ml.ml_bool(ml.isempty(F)) or ml.ml_bool(ml.isempty(G)))):
        F = diskfunv()
        return F
    if ml.ml_bool(ml.ml_not(ml.isa(F, 'diskfunv'))):
        F = ml.ml_times(G, F)
        return F
    nF = ml.ml_getfield(F, 'nComponents')
    if ml.ml_bool(ml.isa(G, 'double')):
        if ml.ml_bool(ml.ml_eq(ml.numel(G), 1)):
            scalar = G
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(F, 'components'), ml.ml_times(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), 1), scalar), 1)
            F = ml.ml_setfield(F, 'components', _nested_tmp)
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(F, 'components'), ml.ml_times(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), 2), scalar), 2)
            F = ml.ml_setfield(F, 'components', _nested_tmp)
        elif ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.size(G, 1), nF)) or ml.ml_bool((ml.ml_bool(ml.ml_getfield(F, 'isTransposed')) and ml.ml_bool(ml.ml_eq(ml.size(G, 2), nF)))))):
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(F, 'components'), ml.ml_times(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), 1), ml.ml_get(G, 1)), 1)
            F = ml.ml_setfield(F, 'components', _nested_tmp)
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(F, 'components'), ml.ml_times(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), 1), ml.ml_get(G, 2)), 2)
            F = ml.ml_setfield(F, 'components', _nested_tmp)
        else:
            ml.error('CHEBFUN:DISKFUNV:times:double', 'DISKFUNV and double size mismatch.')
    elif ml.ml_bool(ml.isa(G, 'diskfunv')):
        _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(F, 'components'), ml.ml_times(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), 1), ml.ml_cell_get(ml.ml_getfield(G, 'components', False), 1)), 1)
        F = ml.ml_setfield(F, 'components', _nested_tmp)
        _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(F, 'components'), ml.ml_times(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), 2), ml.ml_cell_get(ml.ml_getfield(G, 'components', False), 2)), 2)
        F = ml.ml_setfield(F, 'components', _nested_tmp)
    elif ml.ml_bool(ml.isa(G, 'diskfun')):
        _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(F, 'components'), ml.ml_times(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), 1), G), 1)
        F = ml.ml_setfield(F, 'components', _nested_tmp)
        _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(F, 'components'), ml.ml_times(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), 2), G), 2)
        F = ml.ml_setfield(F, 'components', _nested_tmp)
    else:
        ml.error('CHEBFUN:DISKFUNV:times:inputs', 'Unrecognized input arguments.')
    return F
