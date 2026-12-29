"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@treeVar/sortConditions.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')
treeVar = LazySymbol('chebfun_target.translated.treeVar._class', 'treeVar')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def sortConditions(funIn: Any = _UNSET, domain: Any = _UNSET, maxDiffOrders: Any = _UNSET) -> Any:
    idx = ml.ml_empty()
    args = ml.ml_empty()
    argsVec = ml.ml_empty()
    diffOrderList = ml.ml_empty()
    varList = ml.ml_empty()
    numArgs = ml.max(ml.nargin(funIn), ml.length(maxDiffOrders))
    args = ml.cell(numArgs, 1)
    argsVec = ml.zeros(1, numArgs)
    for argCount in ml.ml_iter(ml.ml_colon(1, numArgs)):
        argsVec = ml.ml_set_cow(argsVec, 1, argCount)
        args = ml.ml_cell_set(args, treeVar(argsVec, domain), argCount)
        argsVec = ml.ml_mtimes(0, argsVec)
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.nargin(funIn), 1)) and ml.ml_bool(ml.ml_gt(ml.length(args), 1)))):
        bcResults = ml.ml_get(funIn, args)
    else:
        bcResults = ml.ml_get(funIn, ml.ml_cell_get(args, ml.ML_COLON))
    varList = ml.cell(numArgs, 1)
    diffOrderList = varList
    for tCounter in ml.ml_iter(ml.ml_colon(1, ml.length(bcResults))):
        tempTree = ml.ml_getfield(ml.ml_get(bcResults, tCounter), 'tree')
        ml.assert_(ml.ml_le(ml.sum(ml.ml_getfield(tempTree, 'ID')), 1), 'CHEBFUN:TREEVAR:sortConditions:nonSeparated', 'For initial value problems, only separated conditions are supported.')
        ml.assert_(acceptedCondition(tempTree), 'CHEBFUN:TREEVAR:sortConditions:unsupportedCondition', ml.ml_horzcat('Initial/final condition not supported. Please ensure that the\\n', 'unknown function(s) appear only once in each condition,\\n', "e.g. not as u + u' - 1, and that the coefficient of the unknown\\n", 'function is 1, e.g. not 5*u-1. Alternatively, try solving the\\n', 'problem in collocation mode (see help cheboppref for details).'))
        activeVar = ml.find(ml.ml_eq(ml.ml_getfield(tempTree, 'ID'), 1))
        activeDiffOrder = ml.ml_getfield(tempTree, 'diffOrder')
        activeDiffOrder = ml.ml_get(activeDiffOrder, activeVar)
        varList = ml.ml_cell_set(varList, ml.ml_horzcat(ml.ml_cell_get(varList, activeVar), tCounter), activeVar)
        diffOrderList = ml.ml_cell_set(diffOrderList, ml.ml_horzcat(ml.ml_cell_get(diffOrderList, activeVar), activeDiffOrder), activeVar)
    idx = ml.ml_empty()
    for varCounter in ml.ml_iter(ml.ml_colon(1, numArgs)):
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.sort, ml.ml_cell_get(diffOrderList, varCounter))
        varDiffOrders = _out_0
        diffOrderIndex = _out_1
        ml.assert_(ml.ml_lt(ml.ml_get(varDiffOrders, ml.ml_end(varDiffOrders, 0, 1)), ml.ml_get(maxDiffOrders, varCounter)), 'CHEBFUN:TREEVAR:sortConditions:tooHighOrderCondition', 'The value of a derivative of a too high order was specified.')
        ml.assert_((ml.ml_bool(ml.ml_eq(ml.length(varDiffOrders), 1)) or ml.ml_bool(ml.ml_not(ml.ml_eq(ml.any(ml.diff(varDiffOrders)), 0)))), 'CHEBFUN:TREEVAR:sortConditions:multipleConditionsSameVariable', ml.ml_horzcat('Multiple initial conditions on the same variable/derivative ', 'specified.'))
        ml.assert_((ml.ml_bool(ml.all(ml.ml_eq(ml.diff(varDiffOrders), 1))) and ml.ml_bool(ml.ml_eq(ml.length(varDiffOrders), ml.ml_get(maxDiffOrders, varCounter)))), 'CHEBFUN:TREEVAR:sortConditions:missingConditions', ml.ml_horzcat('Solving an nth order IVP/FVP requires specifying values of the \\n', 'solution and all the (n-1)st derivatives at the endpoint.'))
        ml.assert_((ml.ml_bool(ml.all(ml.ml_eq(ml.diff(varDiffOrders), 1))) and ml.ml_bool(ml.ml_eq(ml.ml_get(varDiffOrders, 1), 0))), 'myError')
        tempIndex = ml.ml_get(ml.ml_cell_get(varList, varCounter), diffOrderIndex)
        idx = ml.ml_horzcat(idx, tempIndex)
    return idx

def acceptedCondition(tree: Any = _UNSET) -> Any:
    accepted = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isstruct(tree))) or ml.ml_bool(ml.ml_eq(ml.ml_getfield(tree, 'height'), 0)))):
        accepted = ml.true
    elif ml.ml_bool(ml.any(ml.strcmp(ml.ml_getfield(tree, 'method'), ml.ml_cell(('plus', 'minus'))))):
        if ml.ml_bool(ml.ml_eq(ml.ml_getfield(tree, 'height'), 1)):
            accepted = ml.true
            return accepted
        if ml.ml_bool(ml.ml_not(ml.isstruct(ml.ml_getfield(tree, 'left')))):
            accepted = acceptedCondition(ml.ml_getfield(tree, 'right'))
        elif ml.ml_bool(ml.ml_not(ml.isstruct(ml.ml_getfield(tree, 'right')))):
            accepted = acceptedCondition(ml.ml_getfield(tree, 'left'))
        elif ml.ml_bool((ml.ml_bool(ml.any(ml.ml_getfield(ml.ml_getfield(tree, 'left'), 'ID'))) and ml.ml_bool(ml.any(ml.ml_getfield(ml.ml_getfield(tree, 'right'), 'ID'))))):
            accepted = ml.false
        else:
            accepted = (ml.ml_bool(acceptedCondition(ml.ml_getfield(tree, 'right'))) and ml.ml_bool(acceptedCondition(ml.ml_getfield(tree, 'right'))))
    elif ml.ml_bool((ml.ml_bool(ml.strcmp(ml.ml_getfield(tree, 'method'), 'diff')) and ml.ml_bool(ml.ml_eq(ml.ml_getfield(tree, 'height'), 1)))):
        accepted = ml.true
    else:
        accepted = ml.false
    return accepted
