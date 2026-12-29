"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfunv/mrdivide.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
diskfunv = LazySymbol('chebfun_nd.translated.diskfunv._class', 'diskfunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mrdivide(F: Any = _UNSET, a: Any = _UNSET) -> Any:
    if F is not _UNSET:
        F = ml.ml_copy(F)
    G = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.isempty(F)) or ml.ml_bool(ml.isempty(a)))):
        G = diskfunv()
        return G
    if ml.ml_bool(ml.ml_not(ml.isa(a, 'double'))):
        ml.error('CHEBFUN:DISKFUNV:mrdivide:nonScalar', 'Division must be scalar valued.')
    G = F
    _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(G, 'components'), ml.ml_mrdivide(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), 1), a), 1)
    G = ml.ml_setfield(G, 'components', _nested_tmp)
    _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(G, 'components'), ml.ml_mrdivide(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), 2), a), 2)
    G = ml.ml_setfield(G, 'components', _nested_tmp)
    return G
