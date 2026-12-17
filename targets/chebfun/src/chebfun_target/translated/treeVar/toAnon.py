"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@treeVar/toAnon.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def toAnon(infix: Any = _UNSET, varArray: Any = _UNSET) -> Any:
    anonFun = ml.ml_empty()
    loadVariables(varArray)
    infix = ml.ml_horzcat('@(t,u) ', infix)
    anonFun = ml.eval(infix)
    return anonFun

def loadVariables(varArray: Any = _UNSET) -> Any:
    for i in ml.ml_iter(ml.ml_colon(1, ml.size(varArray, 1))):
        ml.assignin('caller', ml.ml_cell_get(varArray, i, 1), ml.ml_cell_get(varArray, i, 2))
    return None
