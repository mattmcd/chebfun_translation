"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop/solveivp.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebmatrix = LazySymbol('chebfun_target.translated.chebmatrix._class', 'chebmatrix')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')
treeVar = LazySymbol('chebfun_target.translated.treeVar._class', 'treeVar')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def solveivp(N: Any = _UNSET, rhs: Any = _UNSET, pref: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (N, rhs, pref) if _a is not _UNSET]) + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        varargout = ml.ml_cell()
        info = ml.ml_empty()
        opts = ml.ml_empty()
        y = ml.ml_empty()
        def applyEventsFcn(t: Any = _UNSET, y: Any = _UNSET) -> Any:
            _nargout = ml.nargout()
            with ml.nargout_context(1):
                position = ml.ml_empty()
                isterminal = ml.ml_empty()
                direction = ml.ml_empty()
                position = ml.ml_sub(ml.abs(ml.ml_get(y, varIndex)), ml.ml_get(maxNorm, ml.ML_COLON))
                isterminal = ml.ml_add(1, ml.ml_mtimes(0, maxNorm))
                direction = 0
                return ml.ml_return_n(_nargout, position, isterminal, direction)

        if ml.ml_bool(ml.ml_lt(_nargin, 2)):
            rhs = 0
        elif ml.ml_bool((ml.ml_bool(ml.isa(rhs, 'chebfun')) or ml.ml_bool(ml.isa(rhs, 'chebmatrix')))):
            ml.assert_((ml.ml_bool(ml.ml_eq(ml.ml_get(ml.ml_getfield(rhs, 'domain', False), 1), ml.ml_get(ml.ml_getfield(N, 'domain', False), 1))) and ml.ml_bool(ml.ml_eq(ml.ml_get(ml.ml_getfield(rhs, 'domain', False), ml.ml_end(ml.ml_getfield(rhs, 'domain', False), 0, 1)), ml.ml_get(ml.ml_getfield(N, 'domain', False), ml.ml_end(ml.ml_getfield(N, 'domain', False), 0, 1))))), 'CHEBFUN:CHEBOP:solveivp:domainMismatch', ml.ml_horzcat('The domains of the CHEBOP and the right-hand side of the ', 'equation do not match.'))
        if ml.ml_bool(ml.ml_lt(_nargin, 3)):
            pref = cheboppref()
        if ml.ml_bool(ml.ml_lt(_nargin, 4)):
            displayInfo = chebop.displayIVPinfo
        else:
            displayInfo = ml.ml_cell_get(varargin, 1)
        if ml.ml_bool(ml.ml_not(ml.all(ml.isfinite(ml.ml_getfield(N, 'domain'))))):
            ml.error('CHEBFUN:CHEBOP:solveivp:infDom', 'Solving IVPs on unbounded intervals is not supported.')
        solver = ml.ml_getfield(pref, 'ivpSolver')
        if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.strcmp(solver, 'values')) or ml.ml_bool(ml.strcmp(solver, 'coeffs')))) or ml.ml_bool(ml.isempty(ml.strfind(ml.func2str(solver), 'chebfun.ode'))))):
            _cell_idx = ml.ml_colon(1, _nargout)
            varargout = ml.ml_cell_set(varargout, ml.ml_call_nargout(max(1, ml.ml_int(ml.numel(_cell_idx))), ml.ml_dispatch, 'solvebvp', N, rhs, pref, *(varargin[0] if varargin else ())), _cell_idx)
            info = ml.ml_setfield(info, 'solver', 'Global method')
            return ml.ml_unpack_varargout(varargout, _nargout)
        nVars = ml.ml_dispatch('numVars', N)
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.nargin(N), 2)) and ml.ml_bool(ml.ml_gt(nVars, 1)))):
            cellArg = 1
        else:
            cellArg = 0
        try:
            _out_0, _out_1, _out_2, _out_3, _out_4 = ml.ml_call_nargout(5, treeVar.toFirstOrder, ml.ml_getfield(N, 'op'), rhs, ml.ml_getfield(N, 'domain'), nVars, cellArg)
            anonFun = _out_0
            varIndex = _out_1
            problemDom = _out_2
            coeffs = _out_3
            diffOrders = _out_4
        except Exception as _raw_exc:
            ME = ml.ml_wrap_exception(_raw_exc)
            if ml.ml_bool(ml.ml_not(ml.isempty(ml.regexp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:TREEVAR:.+:notSupported', 'once')))):
                _cell_idx = ml.ml_colon(1, _nargout)
                varargout = ml.ml_cell_set(varargout, ml.ml_call_nargout(max(1, ml.ml_int(ml.numel(_cell_idx))), ml.ml_dispatch, 'solvebvp', N, rhs, pref, *(varargin[0] if varargin else ())), _cell_idx)
                return ml.ml_unpack_varargout(varargout, _nargout)
            else:
                ml.rethrow(ME)
        dom = ml.union(ml.ml_getfield(N, 'domain'), problemDom)
        cheb0 = chebfun((lambda x: ml.ml_mtimes(0, x)), dom)
        if ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(N, 'lbc')))):
            cheb0 = ml.repmat(ml.ml_cell((cheb0,)), ml.length(diffOrders), 1)
            if ml.ml_bool((ml.ml_bool(cellArg) and ml.ml_bool(ml.ml_eq(ml.nargin(ml.ml_getfield(N, 'lbc')), 1)))):
                bcEvalFun = ml.ml_get(ml.ml_getfield(N, 'lbc', False), cheb0)
            else:
                bcEvalFun = ml.ml_get(ml.ml_getfield(N, 'lbc', False), ml.ml_cell_get(cheb0, ml.ML_COLON))
            evalPoint = ml.ml_get(dom, 1)
            odeDom = dom
            isIVP = 1
        else:
            cheb0 = ml.repmat(ml.ml_cell((cheb0,)), ml.length(diffOrders), 1)
            if ml.ml_bool((ml.ml_bool(cellArg) and ml.ml_bool(ml.ml_eq(ml.nargin(ml.ml_getfield(N, 'rbc')), 1)))):
                bcEvalFun = ml.ml_get(ml.ml_getfield(N, 'rbc', False), cheb0)
            else:
                bcEvalFun = ml.ml_get(ml.ml_getfield(N, 'rbc', False), ml.ml_cell_get(cheb0, ml.ML_COLON))
            evalPoint = ml.ml_get(dom, ml.ml_end(dom, 0, 1))
            odeDom = ml.fliplr(dom)
            isIVP = 0
        vanishingCoeffs = ml.false
        for coeffCounter in ml.ml_iter(ml.ml_colon(1, ml.length(coeffs))):
            coeff = ml.ml_cell_get(coeffs, coeffCounter)
            if ml.ml_bool(ml.isa(coeff, 'chebfun')):
                vanishingCoeffs = (ml.ml_bool(vanishingCoeffs) or ml.ml_bool(ml.ml_eq(ml.ml_get(coeff, evalPoint), 0)))
            else:
                vanishingCoeffs = (ml.ml_bool(vanishingCoeffs) or ml.ml_bool(ml.ml_eq(coeff, 0)))
        if ml.ml_bool(vanishingCoeffs):
            ml.error('CHEBFUN:CHEBOP:solveivp:zeroCoeffs', ml.ml_horzcat('Time stepping methods do not support vanishing coefficients at ', 'the endpoint of the domain. Please use global methods instead.'))
        if ml.ml_bool(ml.isa(bcEvalFun, 'chebfun')):
            initVals = ml.ml_neg(ml.ml_get(bcEvalFun, evalPoint))
        else:
            initVals = ml.ml_neg(ml.cellfun(ml.feval, ml.ml_getfield(bcEvalFun, 'blocks'), ml.repmat(ml.ml_cell((evalPoint,)), ml.length(ml.ml_getfield(bcEvalFun, 'blocks')), 1)))
        ml.assert_(ml.ml_eq(ml.sum(diffOrders), ml.length(initVals)), 'CHEBFUN:CHEBOP:solveivp:numConditions', ml.ml_horzcat('The number of initial/final ', 'conditions does not match the\\ndifferential order(s) appearing in the ', 'problem.'))
        if ml.ml_bool(isIVP):
            idx = treeVar.sortConditions(ml.ml_getfield(N, 'lbc'), ml.ml_getfield(N, 'domain'), diffOrders)
        else:
            idx = treeVar.sortConditions(ml.ml_getfield(N, 'rbc'), ml.ml_getfield(N, 'domain'), diffOrders)
        initVals = ml.ml_get(initVals, idx)
        opts = ml.odeset('absTol', ml.ml_getfield(pref, 'ivpAbsTol'), 'relTol', ml.ml_getfield(pref, 'ivpRelTol'))
        opts = ml.ml_setfield(opts, 'happinessCheck', ml.ml_getfield(pref, 'happinessCheck'))
        opts = ml.ml_setfield(opts, 'restartSolver', ml.ml_getfield(pref, 'ivpRestartSolver'))
        maxNorm = ml.ml_getfield(N, 'maxnorm')
        if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isempty(maxNorm))) and ml.ml_bool(ml.ml_not(ml.all(ml.isinf(maxNorm)))))):
            opts = ml.ml_setfield(opts, 'Events', applyEventsFcn)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_get, solver, anonFun, odeDom, initVals, opts)
        t = _out_0
        y = _out_1
        y = ml.ml_get(y, ml.ML_COLON, varIndex)
        numColY = ml.ml_dispatch('numColumns', y)
        if ml.ml_bool(ml.ml_gt(numColY, 1)):
            y = chebmatrix(y)
            y = ml.ml_setfield(y, 'blocks', ml.reshape(ml.ml_getfield(y, 'blocks'), numColY, 1))
        info = ml.ml_setfield(info, 'solver', solver)
        if ml.ml_bool(ml.ml_not(ml.strcmpi(ml.ml_getfield(pref, 'display'), 'off'))):
            ml.ml_get(displayInfo, y, isIVP)
        info = ml.ml_setfield(info, 'solver', solver)
        if ml.ml_bool(ml.ml_not(ml.isa(y, 'chebmatrix'))):
            varargout = ml.ml_cell_set(varargout, y, 1)
            varargout = ml.ml_cell_set(varargout, info, 2)
        elif ml.ml_bool(ml.ml_eq(_nargout, 1)):
            varargout = ml.ml_cell_set(varargout, y, 1)
        elif ml.ml_bool(ml.ml_eq(_nargout, ml.size(y, 1))):
            _cell_idx = ml.ml_colon(1, _nargout)
            varargout = ml.ml_cell_set(varargout, ml.ml_call_nargout(max(1, ml.ml_int(ml.numel(_cell_idx))), ml.deal, y), _cell_idx)
        elif ml.ml_bool(ml.ml_eq(_nargout, ml.ml_add(ml.size(y, 1), 1))):
            _cell_idx = ml.ml_colon(1, ml.ml_sub(_nargout, 1))
            varargout = ml.ml_cell_set(varargout, ml.ml_call_nargout(max(1, ml.ml_int(ml.numel(_cell_idx))), ml.deal, y), _cell_idx)
            varargout = ml.ml_cell_set(varargout, info, _nargout)
        else:
            ml.error('CHEBFUN:CHEBOP:solveivp:numberOfOutputs', 'Incorrect number of outputs.')
        return ml.ml_unpack_varargout(varargout, _nargout)
