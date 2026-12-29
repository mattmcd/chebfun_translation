"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spinoperator/spinoperator.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

class spinoperator(ml.MatlabObject):
    @classmethod
    def _init_default_props(cls, obj: Any) -> None:
        super()._init_default_props(obj)
        obj.domain = ml.ml_empty()
        obj.init = ml.ml_empty()
        obj.lin = ml.ml_empty()
        obj.nonlin = ml.ml_empty()
        obj.tspan = ml.ml_empty()

    def __new__(cls, *args: Any, **kwargs: Any) -> Any:
        obj = object.__new__(cls)
        cls._init_default_props(obj)
        return obj

    def get_numVars(S: Any) -> Any:
        nVars = ml.ml_empty()
        nVars = ml.nargin(ml.ml_getfield(S, 'lin'))
        return nVars

    def get_nonlinearPartCoeffs(S: Any) -> Any:
        Nc = ml.ml_empty()
        N = ml.ml_getfield(S, 'nonlin')
        if ml.ml_bool(ml.ml_eq(ml.isempty(N), 1)):
            Nc = ml.ml_anon((lambda u: ml.ml_mtimes(0, u)), '@(u)0*u')
            return Nc
        func = ml.functions(N)
        wrk = ml.ml_cell_get(ml.ml_getfield(func, 'workspace', False), 1)
        names = ml.fieldnames(wrk)
        if ml.ml_bool(ml.ml_eq(ml.isempty(names), 0)):
            lengthNames = ml.size(names, 1)
            for iter in ml.ml_iter(ml.ml_colon(1, lengthNames)):
                ml.eval(ml.sprintf('%s = wrk.(names{iter});', ml.ml_cell_get(names, iter)))
        strN = ml.func2str(N)
        nVars = ml.nargin(N)
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.isa(S, 'spinop'), 1)) and ml.ml_bool(ml.ml_eq(nVars, 1)))):
            diffOrderTwoOrGreater = ml.regexp(strN, ',\\d*', 'match')
            diffOrderOne = ml.regexp(strN, 'diff(', 'match')
            if ml.ml_bool(ml.ml_eq(ml.isempty(diffOrderTwoOrGreater), 0)):
                diffOrder = ml.ml_get(ml.ml_cell_get(diffOrderTwoOrGreater, 1), ml.ml_colon(2, ml.ml_end(ml.ml_cell_get(diffOrderTwoOrGreater, 1), 0, 1)))
            elif ml.ml_bool(ml.ml_eq(ml.isempty(diffOrderOne), 0)):
                diffOrder = '1'
            else:
                diffOrder = '0'
            Nc = ml.ml_horzcat('@(u) diff(u,', diffOrder, ')')
            Nc = ml.eval(Nc)
        else:
            Nc = 1
        return Nc

    def get_nonlinearPartVals(S: Any) -> Any:
        Nv = ml.ml_empty()
        N = ml.ml_getfield(S, 'nonlin')
        if ml.ml_bool(ml.ml_eq(ml.isempty(N), 1)):
            Nv = ml.ml_anon((lambda u: ml.ml_mtimes(0, u)), '@(u)0*u')
            return Nv
        func = ml.functions(N)
        wrk = ml.ml_cell_get(ml.ml_getfield(func, 'workspace', False), 1)
        names = ml.fieldnames(wrk)
        if ml.ml_bool(ml.ml_eq(ml.isempty(names), 0)):
            lengthNames = ml.size(names, 1)
            for iter in ml.ml_iter(ml.ml_colon(1, lengthNames)):
                ml.eval(ml.sprintf('%s = wrk.(names{iter});', ml.ml_cell_get(names, iter)))
        strN = ml.func2str(N)
        nVars = ml.nargin(N)
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.isa(S, 'spinop'), 1)) and ml.ml_bool(ml.ml_eq(nVars, 1)))):
            oldString = ml.ml_cell(('diff', ',\\d*)'))
            newString = ml.ml_cell(('', ')'))
            Nv = ml.regexprep(strN, oldString, newString)
            Nv = ml.eval(Nv)
        else:
            strNv = ml.func2str(N)
            openParenthesis = ml.strfind(strNv, '(')
            openParenthesis = ml.ml_get(openParenthesis, 1)
            closeParenthesis = ml.strfind(strNv, ')')
            closeParenthesis = ml.ml_get(closeParenthesis, 1)
            variablesNames = ml.ml_get(strNv, ml.ml_colon(ml.ml_add(openParenthesis, 1), ml.ml_sub(closeParenthesis, 1)))
            variablesNames = ml.regexp(variablesNames, ',', 'split')
            strNv = ml.ml_get(strNv, ml.ml_colon(ml.ml_add(closeParenthesis, 1), ml.ml_end(strNv, 0, 1)))
            for iter in ml.ml_iter(ml.ml_colon(1, nVars)):
                idx1 = ml.ml_horzcat(ml.num2str(ml.rats(ml.ml_mrdivide(ml.ml_sub(iter, 1), nVars))), '*', 'length(u)', '+1')
                idx2 = ml.ml_horzcat(ml.num2str(ml.rats(ml.ml_mrdivide(iter, nVars))), '*', 'length(u)')
                strNvNew = ml.strrep(strNv, ml.ml_cell_get(variablesNames, iter), ml.ml_horzcat('u(', idx1, ':', idx2, ',:,:)'))
                strNv = strNvNew
            Nv = ml.ml_horzcat('@(u)', strNvNew)
            Nv = ml.eval(Nv)
        return Nv

    nonlinearPartCoeffs = property(get_nonlinearPartCoeffs)
    nonlinearPartVals = property(get_nonlinearPartVals)
    numVars = property(get_numVars)

# --- Bound standalone @ClassName/*.m methods ---
from . import computeLR as _m_computeLR
spinoperator.computeLR = _m_computeLR.computeLR
from . import feval as _m_feval
spinoperator.feval = _m_feval.feval
from . import solvepde as _m_solvepde
spinoperator.solvepde = staticmethod(_m_solvepde.solvepde)
from . import subsref as _m_subsref
spinoperator.subsref = _m_subsref.subsref

# --- Auto-wired Python operator dunders ---
spinoperator.__call__ = lambda self, *args: spinoperator.feval(self, *args)
