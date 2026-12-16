"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@valsDiscretization/isFactored.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def isFactored(disc: Any = _UNSET) -> Any:
    t = ml.ml_empty()
    t = ml.false
    if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(disc, 'mldivideData')))):
        isFun = ml.ml_dispatch('isFunVariable', ml.ml_getfield(disc, 'source'))
        len_ = ml.ml_add(ml.ml_mtimes(ml.sum(isFun), ml.sum(ml.ml_getfield(disc, 'dimension'))), ml.sum(ml.ml_not(isFun)))
        L = ml.ml_cell_get(ml.ml_getfield(disc, 'mldivideData', False), 1)
        if ml.ml_bool(ml.ml_eq(len_, ml.size(L, 1))):
            t = ml.true
    return t
