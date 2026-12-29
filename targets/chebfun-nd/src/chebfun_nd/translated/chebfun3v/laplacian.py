"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3v/laplacian.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3v = LazySymbol('chebfun_nd.translated.chebfun3v._class', 'chebfun3v')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def laplacian(F: Any = _UNSET) -> Any:
    if F is not _UNSET:
        F = ml.ml_copy(F)
    L = ml.ml_empty()
    if ml.ml_bool(ml.isempty(F)):
        L = chebfun3v()
        return L
    L = F
    for jj in ml.ml_iter(ml.ml_colon(1, ml.ml_getfield(L, 'nComponents'))):
        _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(L, 'components'), ml.ml_dispatch('laplacian', ml.ml_cell_get(ml.ml_getfield(L, 'components', False), jj)), jj)
        L = ml.ml_setfield(L, 'components', _nested_tmp)
    return L
