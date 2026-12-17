"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@treeVar/toRHS.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def toRHS(systemInfix: Any = _UNSET, varArrays: Any = _UNSET, coeffs: Any = _UNSET, indexStart: Any = _UNSET, totalDiffOrders: Any = _UNSET) -> Any:
    anonFun = ml.ml_empty()
    loadVariables(varArrays)
    infixForm = ''
    for sysCounter in ml.ml_iter(ml.ml_colon(1, ml.length(systemInfix))):
        varString = ''
        for orderCounter in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(ml.ml_get(totalDiffOrders, sysCounter), 1))):
            varString = ml.ml_horzcat(varString, ml.sprintf('u(%i); ', ml.ml_add(orderCounter, ml.ml_get(indexStart, sysCounter))))
        if ml.ml_bool(ml.isnumeric(ml.ml_cell_get(coeffs, sysCounter))):
            coeffStr = ml.sprintf('coeffs{%i}', sysCounter)
        else:
            coeffStr = ml.sprintf('coeffs{%i}(t)', sysCounter)
        infixForm = ml.ml_horzcat(infixForm, varString, ml.ml_cell_get(systemInfix, sysCounter), './', coeffStr, '; ')
    infixForm = ml.ml_horzcat('@(t,u)[', infixForm, ']')
    anonFun = ml.eval(infixForm)
    return anonFun

def loadVariables(varArrays: Any = _UNSET) -> Any:
    for arrCounter in ml.ml_iter(ml.ml_colon(1, ml.length(varArrays))):
        varArray = ml.ml_cell_get(varArrays, arrCounter)
        for i in ml.ml_iter(ml.ml_colon(1, ml.size(varArray, 1))):
            ml.assignin('caller', ml.ml_cell_get(varArray, i, 1), ml.ml_cell_get(varArray, i, 2))
    return None
