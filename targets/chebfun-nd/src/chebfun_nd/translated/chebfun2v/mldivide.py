"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2v/mldivide.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2v = LazySymbol('chebfun_nd.translated.chebfun2v._class', 'chebfun2v')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mldivide(f: Any = _UNSET, G: Any = _UNSET) -> Any:
    if G is not _UNSET:
        G = ml.ml_copy(G)
    H = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.isempty(f)) or ml.ml_bool(ml.isempty(G)))):
        H = chebfun2v()
        return H
    if ml.ml_bool(ml.ml_not(ml.isa(f, 'double'))):
        ml.error('CHEBFUN:CHEBFUN2V:mldivide:nonScalar', 'Division must be by a scalar.')
    H = G
    for j in ml.ml_iter(ml.ml_colon(1, ml.ml_getfield(G, 'nComponents'))):
        _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(H, 'components'), ml.ml_mldivide(f, ml.ml_cell_get(ml.ml_getfield(G, 'components', False), j)), j)
        H = ml.ml_setfield(H, 'components', _nested_tmp)
    return H
