"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefunv/mldivide.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
spherefunv = LazySymbol('chebfun_nd.translated.spherefunv._class', 'spherefunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mldivide(C: Any = _UNSET, F: Any = _UNSET) -> Any:
    if F is not _UNSET:
        F = ml.ml_copy(F)
    H = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.isempty(C)) or ml.ml_bool(ml.isempty(F)))):
        H = spherefunv()
        return H
    if ml.ml_bool(ml.ml_not(ml.isa(C, 'double'))):
        ml.error('SPHEREFUN:SPHEREFUNV:mldivide:nonScalar', 'Division must be by a scalar.')
    H = F
    for j in ml.ml_iter(ml.ml_colon(1, 3)):
        _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(H, 'components'), ml.ml_mldivide(C, ml.ml_cell_get(ml.ml_getfield(F, 'components', False), j)), j)
        H = ml.ml_setfield(H, 'components', _nested_tmp)
    return H
