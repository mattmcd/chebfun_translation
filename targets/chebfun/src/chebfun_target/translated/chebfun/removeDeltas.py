"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/removeDeltas.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def removeDeltas(F: Any = _UNSET) -> Any:
    if F is not _UNSET:
        F = ml.ml_copy(F)
    for k in ml.ml_iter(ml.ml_colon(1, ml.length(ml.ml_getfield(F, 'funs')))):
        _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(F, 'funs'), ml.ml_dispatch('removeDeltas', ml.ml_cell_get(ml.ml_getfield(F, 'funs', False), k)), k)
        F = ml.ml_setfield(F, 'funs', _nested_tmp)
    F = ml.ml_setfield(F, 'pointValues', chebfun.getValuesAtBreakpoints(ml.ml_getfield(F, 'funs')))
    return F
