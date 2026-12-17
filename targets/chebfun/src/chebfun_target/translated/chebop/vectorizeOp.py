"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop/vectorizeOp.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def vectorizeOp(funIn: Any = _UNSET) -> Any:
    funOut = ml.ml_empty()
    fVec = ml.vectorize(funIn)
    fFunc = ml.functions(funIn)
    if ml.ml_bool(ml.ml_not(ml.strcmp(ml.ml_getfield(fFunc, 'type'), 'anonymous'))):
        funOut = funIn
        return funOut
    fWork = ml.ml_getfield(fFunc, 'workspace')
    loadVariables(fWork)
    funOut = ml.eval(fVec)
    return funOut

def loadVariables(wSpace: Any = _UNSET) -> Any:
    for wCounter in ml.ml_iter(ml.ml_colon(1, ml.length(wSpace))):
        ws = ml.ml_cell_get(wSpace, wCounter)
        wsFields = ml.fieldnames(ws)
        for varCounter in ml.ml_iter(ml.ml_colon(1, ml.length(wsFields))):
            varName = ml.ml_cell_get(wsFields, varCounter)
            ml.assignin('caller', varName, ml.ml_getfield(ws, str(varName)))
    return None
