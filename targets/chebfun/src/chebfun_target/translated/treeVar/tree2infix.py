"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@treeVar/tree2infix.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def tree2infix(tree: Any = _UNSET, eqno: Any = _UNSET, indexStart: Any = _UNSET, isCoeffFun: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        infixOut = ml.ml_empty()
        varArray = ml.ml_empty()
        if ml.ml_bool(ml.isempty(tree)):
            infixOut = ''
            return ml.ml_return_n(_nargout, infixOut, varArray)
        varCounter = 1
        varArray = ml.ml_empty()
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, toInfix, tree, eqno, indexStart, varCounter, varArray, isCoeffFun)
        infixOut = _out_0
        varCounter = _out_1
        varArray = _out_2
        return ml.ml_return_n(_nargout, infixOut, varArray)

def toInfix(tree: Any = _UNSET, eqno: Any = _UNSET, indexStart: Any = _UNSET, varCounter: Any = _UNSET, varArray: Any = _UNSET, isCoeffFun: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        out = ml.ml_empty()
        if ml.ml_bool(ml.isstruct(tree)):
            numArgs = ml.ml_getfield(tree, 'numArgs')
        else:
            numArgs = ml.ml_neg(1)
        _switch_val = numArgs
        if ml.ml_switch_match(_switch_val, ml.ml_neg(1)):
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, scalarChebfunInfix, eqno, varCounter, tree, varArray, isCoeffFun)
            out = _out_0
            varArray = _out_1
            varCounter = _out_2
        elif ml.ml_switch_match(_switch_val, 0):
            out = ml.sprintf('u(%i)', ml.ml_get(indexStart, ml.ml_getfield(tree, 'ID')))
        elif ml.ml_switch_match(_switch_val, 1):
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, toInfix, ml.ml_getfield(tree, 'center'), eqno, indexStart, varCounter, varArray, isCoeffFun)
            tempOut = _out_0
            varCounter = _out_1
            varArray = _out_2
            out = ml.sprintf('%s(%s)', ml.ml_getfield(tree, 'method'), tempOut)
        elif ml.ml_switch_match(_switch_val, 2):
            if ml.ml_bool(ml.strcmp(ml.ml_getfield(tree, 'method'), 'diff')):
                out = ml.sprintf('u(%i)', ml.ml_add(ml.ml_getfield(tree, 'right'), ml.ml_get(indexStart, ml.ml_getfield(tree, 'ID'))))
                return ml.ml_return_n(_nargout, out, varCounter, varArray)
            if ml.ml_bool(ml.isstruct(ml.ml_getfield(tree, 'left'))):
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, toInfix, ml.ml_getfield(tree, 'left'), eqno, indexStart, varCounter, varArray, isCoeffFun)
                leftInfix = _out_0
                varCounter = _out_1
                varArray = _out_2
            else:
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, scalarChebfunInfix, eqno, varCounter, ml.ml_getfield(tree, 'left'), varArray, isCoeffFun)
                leftInfix = _out_0
                varArray = _out_1
                varCounter = _out_2
            if ml.ml_bool(ml.isstruct(ml.ml_getfield(tree, 'right'))):
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, toInfix, ml.ml_getfield(tree, 'right'), eqno, indexStart, varCounter, varArray, isCoeffFun)
                rightInfix = _out_0
                varCounter = _out_1
                varArray = _out_2
            else:
                _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, scalarChebfunInfix, eqno, varCounter, ml.ml_getfield(tree, 'right'), varArray, isCoeffFun)
                rightInfix = _out_0
                varArray = _out_1
                varCounter = _out_2
            out = ml.sprintf('%s(%s, %s)', ml.ml_getfield(tree, 'method'), leftInfix, rightInfix)
        return ml.ml_return_n(_nargout, out, varCounter, varArray)

def scalarChebfunInfix(eqno: Any = _UNSET, varCounter: Any = _UNSET, tree: Any = _UNSET, varArray: Any = _UNSET, isCoeffFun: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        infixOut = ml.ml_empty()
        varName = ml.sprintf('eq%i_var%i', eqno, varCounter)
        if ml.ml_bool(ml.isnumeric(tree)):
            infixOut = varName
        elif ml.ml_bool(isCoeffFun):
            infixOut = ml.ml_horzcat('compose(t,', varName, ')')
        elif ml.ml_bool(ml.ml_not(isCoeffFun)):
            infixOut = ml.ml_horzcat('feval(', varName, ',t)')
        varArray = ml.ml_vertcat(varArray, ml.ml_cell((varName, tree)))
        varCounter = ml.ml_add(varCounter, 1)
        return ml.ml_return_n(_nargout, infixOut, varArray, varCounter)
