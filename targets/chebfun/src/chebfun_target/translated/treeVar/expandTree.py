"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@treeVar/expandTree.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
treeVar = LazySymbol('chebfun_target.translated.treeVar._class', 'treeVar')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def expandTree(tree: Any = _UNSET, maxOrder: Any = _UNSET) -> Any:
    if tree is not _UNSET:
        tree = ml.ml_copy(tree)
    newTree = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isstruct(tree))) or ml.ml_bool(ml.ml_le(ml.ml_getfield(tree, 'height'), 1)))) or ml.ml_bool(ml.all(ml.ml_lt(ml.ml_getfield(tree, 'diffOrder'), maxOrder))))) or ml.ml_bool((ml.ml_bool(ml.ml_not(ml.ml_getfield(tree, 'hasTerms'))) and ml.ml_bool(ml.ml_le(ml.sum(ml.ml_getfield(tree, 'ID')), 1)))))):
        newTree = tree
    elif ml.ml_bool(ml.ml_eq(ml.ml_getfield(tree, 'numArgs'), 1)):
        newTree = ml.ml_dispatch('expandTree', ml.ml_getfield(tree, 'center'), maxOrder)
    elif ml.ml_bool(ml.any(ml.strcmp(ml.ml_getfield(tree, 'method'), ml.ml_cell(('plus', 'minus'))))):
        tree = ml.ml_setfield(tree, 'left', treeVar.expandTree(ml.ml_getfield(tree, 'left'), maxOrder))
        tree = ml.ml_setfield(tree, 'right', treeVar.expandTree(ml.ml_getfield(tree, 'right'), maxOrder))
        newTree = tree
    else:
        if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isstruct(ml.ml_getfield(tree, 'left'))) and ml.ml_bool(ml.isstruct(ml.ml_getfield(tree, 'right'))))) and ml.ml_bool(ml.any(ml.ml_eq(ml.ml_getfield(tree, 'diffOrder'), maxOrder))))):
            ml.error('CHEBFUN:TREEVAR:expandTree:nonlinearity', ml.ml_horzcat('Nonlinearity in highest order derivative detected.\\n', 'Unable to convert to first order format.'))
        if ml.ml_bool(ml.ml_not(ml.isstruct(ml.ml_getfield(tree, 'left')))):
            leftNumArgs = 0
        else:
            leftNumArgs = ml.ml_getfield(ml.ml_getfield(tree, 'left'), 'numArgs')
        if ml.ml_bool(ml.ml_not(ml.isstruct(ml.ml_getfield(tree, 'right')))):
            rightDiffOrder = 0
            rightNumArgs = 0
        else:
            rightNumArgs = ml.ml_getfield(ml.ml_getfield(tree, 'right'), 'numArgs')
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(leftNumArgs, 0)) or ml.ml_bool((ml.ml_bool(ml.strcmp(ml.ml_getfield(ml.ml_getfield(tree, 'left'), 'method'), 'diff')) and ml.ml_bool(ml.ml_le(ml.ml_getfield(ml.ml_getfield(tree, 'left'), 'height'), 1)))))):
            leftTree = ml.ml_getfield(tree, 'left')
            leftDiffOrder = ml.ml_mtimes(0, ml.ml_getfield(tree, 'diffOrder'))
            leftHeight = 0
            splitLeft = ml.false
        elif ml.ml_bool(ml.ml_eq(leftNumArgs, 1)):
            leftTree = treeVar.expandTree(ml.ml_getfield(tree, 'left'), maxOrder)
            leftDiffOrder = ml.ml_getfield(leftTree, 'diffOrder')
            leftHeight = ml.ml_getfield(leftTree, 'height')
            splitLeft = ml.false
        else:
            leftLeft = treeVar.expandTree(ml.ml_getfield(ml.ml_getfield(tree, 'left'), 'left'), maxOrder)
            leftRight = treeVar.expandTree(ml.ml_getfield(ml.ml_getfield(tree, 'left'), 'right'), maxOrder)
            splitLeft = ml.true
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(rightNumArgs, 0)) or ml.ml_bool((ml.ml_bool(ml.strcmp(ml.ml_getfield(ml.ml_getfield(tree, 'right'), 'method'), 'diff')) and ml.ml_bool(ml.ml_le(ml.ml_getfield(ml.ml_getfield(tree, 'right'), 'height'), 1)))))):
            rightTree = ml.ml_getfield(tree, 'right')
            rightDiffOrder = ml.ml_mtimes(0, ml.ml_getfield(tree, 'diffOrder'))
            rightHeight = 0
            splitRight = ml.false
        elif ml.ml_bool(ml.ml_eq(rightNumArgs, 1)):
            rightTree = treeVar.expandTree(ml.ml_getfield(tree, 'right'), maxOrder)
            rightDiffOrder = ml.ml_getfield(rightTree, 'diffOrder')
            rightHeight = 0
            splitRight = ml.false
        else:
            rightLeft = treeVar.expandTree(ml.ml_getfield(ml.ml_getfield(tree, 'right'), 'left'), maxOrder)
            rightRight = treeVar.expandTree(ml.ml_getfield(ml.ml_getfield(tree, 'right'), 'right'), maxOrder)
            splitRight = ml.true
        if ml.ml_bool((ml.ml_bool(ml.ml_not(splitLeft)) and ml.ml_bool(ml.ml_not(splitRight)))):
            newLeft = leftTree
            newRight = rightTree
        elif ml.ml_bool((ml.ml_bool(splitLeft) and ml.ml_bool(ml.ml_not(splitRight)))):
            newLeft = ml.struct('method', 'times', 'numArgs', 2, 'left', leftLeft, 'right', rightTree, 'diffOrder', ml.max(getDifforder(leftLeft), rightDiffOrder), 'height', ml.ml_add(ml.max(getHeight(leftLeft), rightHeight), 1), 'hasTerms', (ml.ml_bool(getHasTerms(leftLeft)) or ml.ml_bool(getHasTerms(rightTree))))
            newRight = ml.struct('method', 'times', 'numArgs', 2, 'left', leftRight, 'right', rightTree, 'diffOrder', ml.ml_add(ml.max(getDifforder(leftRight), rightDiffOrder), 1), 'height', ml.ml_add(ml.max(getHeight(leftRight), rightHeight), 1), 'hasTerms', (ml.ml_bool(getHasTerms(leftRight)) or ml.ml_bool(getHasTerms(rightTree))))
        elif ml.ml_bool((ml.ml_bool(ml.ml_not(splitLeft)) and ml.ml_bool(splitRight))):
            newLeft = ml.struct('method', 'times', 'numArgs', 2, 'left', leftTree, 'right', rightLeft, 'diffOrder', ml.max(leftDiffOrder, getDifforder(rightLeft)), 'height', ml.ml_add(ml.max(leftHeight, getHeight(rightLeft)), 1), 'hasTerms', (ml.ml_bool(getHasTerms(leftTree)) or ml.ml_bool(getHasTerms(rightLeft))))
            newRight = ml.struct('method', 'times', 'numArgs', 2, 'left', leftTree, 'right', rightRight, 'diffOrder', ml.max(leftDiffOrder, getDifforder(rightRight)), 'height', ml.max(leftHeight, ml.ml_add(getHeight(rightRight), 1)), 'hasTerms', (ml.ml_bool(getHasTerms(leftTree)) or ml.ml_bool(getHasTerms(rightRight))))
        if ml.ml_bool(ml.ml_getfield(newLeft, 'hasTerms')):
            newLeft = treeVar.expandTree(newLeft, maxOrder)
        if ml.ml_bool(ml.ml_getfield(newRight, 'hasTerms')):
            newRight = treeVar.expandTree(newRight, maxOrder)
        newTree = ml.struct('method', 'plus', 'numArgs', 2, 'left', newLeft, 'right', newRight, 'diffOrder', ml.max(ml.ml_getfield(newLeft, 'diffOrder'), ml.ml_getfield(newRight, 'diffOrder')), 'height', ml.ml_add(ml.max(ml.ml_getfield(newLeft, 'height'), ml.ml_getfield(newRight, 'height')), 1), 'hasTerms', (ml.ml_bool(ml.ml_getfield(newLeft, 'hasTerms')) or ml.ml_bool(ml.ml_getfield(newRight, 'hasTerms'))))
    return newTree

def getDifforder(treeIn: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    if ml.ml_bool(ml.isstruct(treeIn)):
        out = ml.ml_getfield(treeIn, 'diffOrder')
    else:
        out = 0
    return out

def getHeight(treeIn: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    if ml.ml_bool(ml.isstruct(treeIn)):
        out = ml.ml_getfield(treeIn, 'height')
    else:
        out = 0
    return out

def getHasTerms(treeIn: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    if ml.ml_bool(ml.isstruct(treeIn)):
        out = ml.ml_getfield(treeIn, 'hasTerms')
    else:
        out = 0
    return out
