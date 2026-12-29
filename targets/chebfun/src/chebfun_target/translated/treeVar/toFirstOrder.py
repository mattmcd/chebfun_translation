"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@treeVar/toFirstOrder.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebmatrix = LazySymbol('chebfun_target.translated.chebmatrix._class', 'chebmatrix')
domain = LazySymbol('chebfun_target.translated.domain._class', 'domain')
treeVar = LazySymbol('chebfun_target.translated.treeVar._class', 'treeVar')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def toFirstOrder(funIn: Any = _UNSET, rhs: Any = _UNSET, domain: Any = _UNSET, numArgs: Any = _UNSET, cellArg: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (funIn, rhs, domain, numArgs, cellArg) if _a is not _UNSET])
        funOut = ml.ml_empty()
        indexStart = ml.ml_empty()
        problemDom = ml.ml_empty()
        coeffs = ml.ml_empty()
        totalDiffOrders = ml.ml_empty()
        args = ml.ml_empty()
        argsVec = ml.ml_empty()
        coeffArg = ml.ml_empty()
        systemInfix = ml.ml_empty()
        varArrays = ml.ml_empty()
        t = chebfun((lambda t: t), domain)
        if ml.ml_bool(ml.ml_lt(_nargin, 4)):
            numArgs = ml.max(1, ml.ml_sub(ml.nargin(funIn), 1))
            cellArg = ml.false
        args = ml.cell(numArgs, 1)
        argsVec = ml.zeros(1, numArgs)
        for argCount in ml.ml_iter(ml.ml_colon(1, numArgs)):
            argsVec = ml.ml_set_cow(argsVec, 1, argCount)
            args = ml.ml_cell_set(args, treeVar(argsVec, domain), argCount)
            argsVec = ml.ml_mtimes(0, argsVec)
        if ml.ml_bool(cellArg):
            fevalResult = ml.ml_get(funIn, t, args)
        else:
            if ml.ml_bool(ml.ml_eq(ml.nargin(funIn), 1)):
                fevalResult = ml.ml_get(funIn, ml.ml_cell_get(args, ml.ML_COLON))
            else:
                fevalResult = ml.ml_get(funIn, t, ml.ml_cell_get(args, ml.ML_COLON))
        if ml.ml_bool((ml.ml_bool(ml.isnumeric(rhs)) and ml.ml_bool(ml.ml_eq(ml.length(rhs), 1)))):
            rhs = ml.repmat(rhs, ml.size(fevalResult))
        if ml.ml_bool(ml.ml_not(ml.isa(rhs, 'chebmatrix'))):
            rhs = chebmatrix(rhs, domain)
        systemInfix = ml.cell(ml.length(fevalResult), 1)
        coeffs = systemInfix
        varArrays = systemInfix
        problemDom = ml.ml_getfield(ml.ml_get(fevalResult, 1), 'domain')
        for resCounter in ml.ml_iter(ml.ml_colon(2, ml.length(fevalResult))):
            problemDom = ml.union(problemDom, ml.ml_getfield(ml.ml_get(fevalResult, resCounter), 'domain'))
        problemDom = ml.union(problemDom, ml.ml_getfield(rhs, 'domain'))
        totalDiffOrders = ml.zeros(1, numArgs)
        for wCounter in ml.ml_iter(ml.ml_colon(1, ml.length(fevalResult))):
            totalDiffOrders = ml.max(totalDiffOrders, ml.ml_getfield(ml.ml_getfield(ml.ml_get(fevalResult, wCounter), 'tree'), 'diffOrder'))
        indexStart = ml.ml_horzcat(1, ml.ml_add(ml.cumsum(ml.ml_get(totalDiffOrders, ml.ml_colon(1, ml.ml_sub(ml.ml_end(totalDiffOrders, 0, 1), 1)))), 1))
        indexStartDer = ml.ml_add(indexStart, ml.ml_colon(0, ml.ml_sub(numArgs, 1)))
        coeffArg = ml.zeros(1, ml.ml_add(ml.ml_get(indexStartDer, ml.ml_end(indexStartDer, 0, 1)), ml.ml_get(totalDiffOrders, ml.ml_end(totalDiffOrders, 0, 1))))
        for wCounter in ml.ml_iter(ml.ml_colon(1, ml.length(fevalResult))):
            res = ml.ml_get(fevalResult, wCounter)
            diffOrders = ml.ml_getfield(ml.ml_getfield(res, 'tree'), 'diffOrder')
            if ml.ml_bool(ml.ml_gt(ml.sum(ml.ml_eq(totalDiffOrders, diffOrders)), 1)):
                ml.error('CHEBFUN:TREEVAR:toFirstOrder:diffOrders', ml.ml_horzcat('The highest order derivative of more than one variable ', 'appears to be\\npresent in the same equation. ', 'Unable to convert to first order format.'))
            expTree = treeVar.expandTree(ml.ml_getfield(res, 'tree'), totalDiffOrders)
            _out_0, _out_1 = ml.ml_call_nargout(2, treeVar.splitTree, expTree, totalDiffOrders)
            newTree = _out_0
            derTree = _out_1
            if ml.ml_bool(ml.isempty(newTree)):
                newTree = 0
            maxDerLoc = ml.find(ml.ml_eq(ml.ml_getfield(expTree, 'diffOrder'), totalDiffOrders))
            isCoeffFun = ml.true
            _out_0, _out_1 = ml.ml_call_nargout(2, treeVar.tree2infix, derTree, maxDerLoc, indexStartDer, isCoeffFun)
            infixDer = _out_0
            varArrayDer = _out_1
            coeffFun = treeVar.toAnon(infixDer, varArrayDer)
            coeffArg = ml.ml_mtimes(0, coeffArg)
            if ml.ml_bool(ml.ml_eq(maxDerLoc, numArgs)):
                coeffArg = ml.ml_set_cow(coeffArg, 1, ml.ml_end(coeffArg, 0, 1))
            else:
                coeffArg = ml.ml_set_cow(coeffArg, 1, ml.ml_sub(ml.ml_get(indexStartDer, ml.ml_add(maxDerLoc, 1)), 1))
            coeffs = ml.ml_cell_set(coeffs, ml.ml_get(coeffFun, t, coeffArg), maxDerLoc)
            newTree = ml.struct('method', 'minus', 'numArgs', 2, 'left', ml.ml_cell_get(rhs, wCounter), 'right', newTree)
            isCoeffFun = ml.false
            _out_0, _out_1 = ml.ml_call_nargout(2, treeVar.tree2infix, newTree, maxDerLoc, indexStart, isCoeffFun)
            infix = _out_0
            varArray = _out_1
            systemInfix = ml.ml_cell_set(systemInfix, infix, maxDerLoc)
            varArrays = ml.ml_cell_set(varArrays, varArray, maxDerLoc)
        funOut = treeVar.toRHS(systemInfix, varArrays, coeffs, indexStart, totalDiffOrders)
        return ml.ml_return_n(_nargout, funOut, indexStart, problemDom, coeffs, totalDiffOrders)
