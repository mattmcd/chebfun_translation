"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2v/mrdivide.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2v = LazySymbol('chebfun_nd.translated.chebfun2v._class', 'chebfun2v')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mrdivide(F: Any = _UNSET, g: Any = _UNSET) -> Any:
    if F is not _UNSET:
        F = ml.ml_copy(F)
    H = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.isempty(F)) or ml.ml_bool(ml.isempty(g)))):
        H = chebfun2v()
        return H
    if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isa(g, 'double'))) and ml.ml_bool(ml.ml_not(ml.isa(g, 'chebfun2'))))):
        ml.error('CHEBFUN:CHEBFUN2V:mrdivide:nonScalar', 'Division must be scalar valued.')
    if ml.ml_bool(ml.isa(g, 'double')):
        H = F
        for j in ml.ml_iter(ml.ml_colon(1, ml.ml_getfield(F, 'nComponents'))):
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(H, 'components'), ml.ml_mrdivide(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), j), g), j)
            H = ml.ml_setfield(H, 'components', _nested_tmp)
    else:
        H = F
        for j in ml.ml_iter(ml.ml_colon(1, ml.ml_getfield(F, 'nComponents'))):
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(H, 'components'), ml.ml_rdivide(ml.ml_cell_get(ml.ml_getfield(F, 'components', False), j), g), j)
            H = ml.ml_setfield(H, 'components', _nested_tmp)
    return H
