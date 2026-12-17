"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@treeVar/splitTree.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
treeVar = LazySymbol('chebfun_target.translated.treeVar._class', 'treeVar')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def splitTree(tree: Any = _UNSET, maxOrder: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        newTree = ml.ml_empty()
        derTree = ml.ml_empty()
        diffVar = ml.ml_gt(maxOrder, 0)
        if ml.ml_bool(ml.ml_not(ml.isstruct(tree))):
            newTree = tree
            derTree = ml.ml_empty()
            return ml.ml_return_n(_nargout, newTree, derTree)
        treeDiffOrder = ml.ml_getfield(tree, 'diffOrder')
        if ml.ml_bool(ml.all(ml.ml_lt(ml.ml_get(treeDiffOrder, diffVar), ml.ml_get(maxOrder, diffVar)))):
            newTree = tree
            derTree = ml.ml_empty()
            return ml.ml_return_n(_nargout, newTree, derTree)
        _switch_val = ml.ml_getfield(tree, 'numArgs')
        if ml.ml_switch_match(_switch_val, 1):
            if ml.ml_bool(ml.strcmp(ml.ml_getfield(tree, 'method'), 'uminus')):
                tempTree = ml.struct('method', 'times', 'numArgs', 2, 'left', ml.ml_neg(1), 'right', ml.ml_getfield(tree, 'center'), 'diffOrder', ml.ml_getfield(tree, 'diffOrder'), 'height', ml.ml_getfield(tree, 'height'), 'ID', ml.ml_getfield(tree, 'ID'), 'hasTerms', ml.ml_getfield(tree, 'hasTerms'))
                _out_0, _out_1 = ml.ml_call_nargout(2, treeVar.splitTree, tempTree, maxOrder)
                newTree = _out_0
                derTree = _out_1
            else:
                _out_0, _out_1 = ml.ml_call_nargout(2, treeVar.splitTree, ml.ml_getfield(tree, 'center'), maxOrder)
                newTree = _out_0
                derTree = _out_1
        elif ml.ml_switch_match(_switch_val, 2):
            if ml.ml_bool(ml.any(ml.strcmp(ml.ml_getfield(tree, 'method'), ml.ml_cell(('diff', 'times', 'rdivide'))))):
                newTree = ml.ml_empty()
                derTree = tree
            else:
                _out_0, _out_1 = ml.ml_call_nargout(2, treeVar.splitTree, ml.ml_getfield(tree, 'left'), maxOrder)
                newTreeLeft = _out_0
                derTreeLeft = _out_1
                _out_0, _out_1 = ml.ml_call_nargout(2, treeVar.splitTree, ml.ml_getfield(tree, 'right'), maxOrder)
                newTreeRight = _out_0
                derTreeRight = _out_1
                if ml.ml_bool(ml.isempty(newTreeLeft)):
                    newTree = oneTreeFromRight(newTreeRight, ml.ml_getfield(tree, 'method'))
                elif ml.ml_bool(ml.isempty(newTreeRight)):
                    newTree = newTreeLeft
                elif ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isstruct(newTreeLeft))) and ml.ml_bool(ml.ml_not(ml.isstruct(newTreeRight))))):
                    newTree = ml.eval(ml.ml_horzcat(ml.ml_getfield(tree, 'method'), '(newTreeLeft, newTreeRight)'))
                else:
                    if ml.ml_bool(ml.ml_not(ml.isstruct(newTreeLeft))):
                        newDiffOrder = ml.ml_getfield(newTreeRight, 'diffOrder')
                        newHeight = ml.ml_getfield(newTreeRight, 'height')
                    elif ml.ml_bool(ml.ml_not(ml.isstruct(newTreeRight))):
                        newDiffOrder = ml.ml_getfield(newTreeLeft, 'diffOrder')
                        newHeight = ml.ml_getfield(newTreeLeft, 'height')
                    else:
                        newDiffOrder = ml.max(ml.ml_getfield(newTreeLeft, 'diffOrder'), ml.ml_getfield(newTreeRight, 'diffOrder'))
                        newHeight = ml.max(ml.ml_getfield(newTreeLeft, 'height'), ml.ml_getfield(newTreeRight, 'height'))
                    newTree = ml.struct('method', ml.ml_getfield(tree, 'method'), 'numArgs', ml.ml_getfield(tree, 'numArgs'), 'left', newTreeLeft, 'right', newTreeRight, 'diffOrder', newDiffOrder, 'height', newHeight)
                if ml.ml_bool(ml.isempty(derTreeLeft)):
                    derTree = oneTreeFromRight(derTreeRight, ml.ml_getfield(tree, 'method'))
                elif ml.ml_bool(ml.isempty(derTreeRight)):
                    derTree = derTreeLeft
                else:
                    derTree = ml.struct('method', ml.ml_getfield(tree, 'method'), 'numArgs', ml.ml_getfield(tree, 'numArgs'), 'left', derTreeLeft, 'right', derTreeRight, 'diffOrder', ml.max(ml.ml_getfield(derTreeLeft, 'diffOrder'), ml.ml_getfield(derTreeRight, 'diffOrder')), 'height', ml.max(ml.ml_getfield(derTreeLeft, 'height'), ml.ml_getfield(derTreeRight, 'height')))
        return ml.ml_return_n(_nargout, newTree, derTree)

def oneTreeFromRight(tree: Any = _UNSET, operator: Any = _UNSET) -> Any:
    ot = ml.ml_empty()
    if ml.ml_bool(ml.strcmp(operator, 'minus')):
        if ml.ml_bool(ml.isstruct(tree)):
            ot = ml.struct('method', 'uminus', 'numArgs', 1, 'center', tree, 'diffOrder', ml.ml_getfield(tree, 'diffOrder'), 'ID', ml.ml_getfield(tree, 'ID'), 'height', ml.ml_add(ml.ml_getfield(tree, 'height'), 1))
        else:
            ot = ml.ml_neg(tree)
    else:
        ot = tree
    return ot
