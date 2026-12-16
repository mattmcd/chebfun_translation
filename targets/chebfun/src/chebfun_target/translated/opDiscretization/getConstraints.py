"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@opDiscretization/getConstraints.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def getConstraints(disc: Any = _UNSET) -> Any:
    B = ml.ml_empty()
    disc2 = ml.ml_empty()
    dom = ml.ml_getfield(disc, 'domain')
    dim = ml.ml_getfield(disc, 'dimension')
    dimAdjust = ml.ml_get(ml.ml_getfield(disc, 'dimAdjust', False), 1, ml.ML_COLON)
    discType = ml.str2func(ml.class_(disc))
    L = ml.ml_getfield(disc, 'source')
    B = ml.ml_empty()
    if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(L, 'constraint')))):
        disc2 = ml.ml_get(discType, ml.ml_getfield(ml.ml_getfield(L, 'constraint'), 'functional'), dim, dom)
        numRows = ml.size(ml.ml_getfield(disc2, 'source'), 1)
        disc2 = ml.ml_setfield(disc2, 'dimAdjust', ml.repmat(dimAdjust, numRows, 1))
        B = ml.ml_dispatch('matrix', disc2, dim, dom)
    if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(L, 'continuity')))):
        disc2 = ml.ml_get(discType, ml.ml_getfield(ml.ml_getfield(L, 'continuity'), 'functional'), dim, dom)
        numRows = ml.size(ml.ml_getfield(disc2, 'source'), 1)
        disc2 = ml.ml_setfield(disc2, 'dimAdjust', ml.repmat(dimAdjust, numRows, 1))
        B = ml.ml_vertcat(ml.ml_dispatch('matrix', disc2, dim, dom), B)
    return B
