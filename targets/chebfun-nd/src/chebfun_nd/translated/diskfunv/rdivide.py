"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfunv/rdivide.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
diskfunv = LazySymbol('chebfun_nd.translated.diskfunv._class', 'diskfunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def rdivide(F: Any = _UNSET, G: Any = _UNSET) -> Any:
    if F is not _UNSET:
        F = ml.ml_copy(F)
    if G is not _UNSET:
        G = ml.ml_copy(G)
    H = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.isempty(F)) or ml.ml_bool(ml.isempty(G)))):
        F = diskfunv()
        return F
    if ml.ml_bool((ml.ml_bool(ml.isa(F, 'diskfunv')) and ml.ml_bool(ml.isa(G, 'diskfunv')))):
        _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(F, 'components'), ml.ml_rdivide(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), 1), ml.ml_cell_get(ml.ml_getfield(G, 'components', False), 1)), 1)
        F = ml.ml_setfield(F, 'components', _nested_tmp)
        _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(F, 'components'), ml.ml_rdivide(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), 2), ml.ml_cell_get(ml.ml_getfield(G, 'components', False), 2)), 2)
        F = ml.ml_setfield(F, 'components', _nested_tmp)
    elif ml.ml_bool((ml.ml_bool(ml.isa(F, 'diskfunv')) and ml.ml_bool((ml.ml_bool(ml.isa(G, 'diskfun')) or ml.ml_bool(ml.isa(G, 'double')))))):
        _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(F, 'components'), ml.ml_rdivide(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), 1), G), 1)
        F = ml.ml_setfield(F, 'components', _nested_tmp)
        _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(F, 'components'), ml.ml_rdivide(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), 2), G), 2)
        F = ml.ml_setfield(F, 'components', _nested_tmp)
    elif ml.ml_bool((ml.ml_bool(ml.isa(G, 'diskfunv')) and ml.ml_bool((ml.ml_bool(ml.isa(F, 'diskfun')) or ml.ml_bool(ml.isa(F, 'double')))))):
        H = G
        _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(H, 'components'), ml.ml_rdivide(F, ml.ml_cell_get(ml.ml_getfield(H, 'components', False), 1)), 1)
        H = ml.ml_setfield(H, 'components', _nested_tmp)
        _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(H, 'components'), ml.ml_rdivide(F, ml.ml_cell_get(ml.ml_getfield(H, 'components', False), 2)), 2)
        H = ml.ml_setfield(H, 'components', _nested_tmp)
        F = H
    else:
        ml.error('CHEBFUN:DISKFUNV:rdivide:inputs', 'Unrecognized input arguments.')
    return F
