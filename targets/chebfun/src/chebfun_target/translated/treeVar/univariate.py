"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@treeVar/univariate.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def univariate(treeIn: Any = _UNSET, method: Any = _UNSET) -> Any:
    treeOut = ml.ml_empty()
    treeOut = ml.struct('method', method, 'numArgs', 1, 'center', treeIn, 'diffOrder', ml.ml_getfield(treeIn, 'diffOrder'), 'height', ml.ml_add(ml.ml_getfield(treeIn, 'height'), 1), 'ID', ml.ml_getfield(treeIn, 'ID'), 'hasTerms', ml.ml_getfield(treeIn, 'hasTerms'))
    return treeOut
