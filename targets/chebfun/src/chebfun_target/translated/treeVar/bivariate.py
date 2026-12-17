"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@treeVar/bivariate.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def bivariate(leftTree: Any = _UNSET, rightTree: Any = _UNSET, method: Any = _UNSET, type: Any = _UNSET) -> Any:
    treeOut = ml.ml_empty()
    isPM = ml.any(ml.strcmp(method, ml.ml_cell(('plus', 'minus'))))
    if ml.ml_bool(ml.ml_eq(type, 2)):
        treeOut = ml.struct('method', method, 'numArgs', 2, 'left', leftTree, 'right', rightTree, 'diffOrder', ml.max(ml.ml_getfield(leftTree, 'diffOrder'), ml.ml_getfield(rightTree, 'diffOrder')), 'ID', ml.ml_or(ml.ml_getfield(leftTree, 'ID'), ml.ml_getfield(rightTree, 'ID')), 'height', ml.ml_add(ml.max(ml.ml_getfield(leftTree, 'height'), ml.ml_getfield(rightTree, 'height')), 1), 'hasTerms', (ml.ml_bool((ml.ml_bool(isPM) or ml.ml_bool(ml.ml_getfield(leftTree, 'hasTerms')))) or ml.ml_bool(ml.ml_getfield(rightTree, 'hasTerms'))))
    elif ml.ml_bool(ml.ml_eq(type, 1)):
        treeOut = ml.struct('method', method, 'numArgs', 2, 'left', leftTree, 'right', rightTree, 'diffOrder', ml.ml_getfield(rightTree, 'diffOrder'), 'height', ml.ml_add(ml.ml_getfield(rightTree, 'height'), 1), 'ID', ml.ml_getfield(rightTree, 'ID'), 'hasTerms', (ml.ml_bool(isPM) or ml.ml_bool(ml.ml_getfield(rightTree, 'hasTerms'))))
    else:
        treeOut = ml.struct('method', method, 'numArgs', 2, 'left', leftTree, 'right', rightTree, 'diffOrder', ml.ml_getfield(leftTree, 'diffOrder'), 'height', ml.ml_add(ml.ml_getfield(leftTree, 'height'), 1), 'ID', ml.ml_getfield(leftTree, 'ID'), 'hasTerms', (ml.ml_bool(isPM) or ml.ml_bool(ml.ml_getfield(leftTree, 'hasTerms'))))
    return treeOut
