"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop/solvebvp.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebmatrix = LazySymbol('chebfun_target.translated.chebmatrix._class', 'chebmatrix')
chebop = LazySymbol('chebfun_target.translated.chebop._class', 'chebop')
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def solvebvp(N: Any = _UNSET, rhs: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargin = [list(_varargin)] if _varargin else []
        if N is not _UNSET:
            N = ml.ml_copy(N)
        varargout = ml.ml_cell()
        info = ml.ml_empty()
        u0 = ml.ml_empty()
        _out_0, _out_1 = ml.ml_call_nargout(2, parseInputs, *(varargin[0] if varargin else ()))
        pref = _out_0
        displayInfo = _out_1
        nVars = ml.ml_dispatch('numVars', N)
        if ml.ml_bool(ml.ml_eq(ml.nargin(N), 1)):
            N = ml.ml_setfield(N, 'op', (lambda N=N: (lambda x, u: ml.ml_get(ml.ml_getfield(N, 'op', False), u)))())
        dom = ml.ml_getfield(N, 'domain')
        if ml.ml_bool(ml.isempty(ml.ml_getfield(N, 'init'))):
            zeroFun = chebfun(0, dom)
            u0 = ml.cell(nVars, 1)
            for k in ml.ml_iter(ml.ml_colon(1, nVars)):
                u0 = ml.ml_cell_set(u0, zeroFun, k)
            u0 = chebmatrix(u0)
        else:
            u0 = ml.ml_getfield(N, 'init')
            if ml.ml_bool(ml.isa(u0, 'chebfun')):
                u0 = chebmatrix(u0)
        x = chebfun((lambda x: x), dom)
        _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'linearize', N, u0, x)
        L = _out_0
        residual = _out_1
        isLinear = _out_2
        maxDiffOrder = ml.max(ml.max(ml.ml_getfield(L, 'diffOrder')))
        if ml.ml_bool((ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_gt(maxDiffOrder, 0)) and ml.ml_bool(ml.isempty(ml.ml_getfield(N, 'lbc'))))) and ml.ml_bool(ml.isempty(ml.ml_getfield(N, 'rbc'))))) and ml.ml_bool(ml.isempty(ml.ml_getfield(N, 'bc'))))):
            ml.error('CHEBFUN:CHEBOP:solvebvp:bcEmpty', 'Boundary conditions must be provided.')
        warnState = ml.warning()
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.lastwarn)
        ignored = _out_0
        lastwarnID = _out_1
        if ml.ml_bool(ml.strcmp(lastwarnID, 'CHEBFUN:CHEBOP:linearize:bcConcat')):
            ml.warning('off', 'CHEBFUN:CHEBOP:linearize:bcConcat')
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, residual)
        numRow = _out_0
        numCol = _out_1
        if ml.ml_bool(ml.isnumeric(rhs)):
            if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.all(ml.ml_eq(ml.size(rhs), ml.ml_horzcat(numRow, numCol))))) and ml.ml_bool(ml.ml_gt(ml.max(ml.size(rhs)), 1)))):
                if ml.ml_bool(ml.all(ml.ml_eq(ml.size(rhs), ml.ml_horzcat(numCol, numRow)))):
                    ml.warning('CHEBFUN:CHEBOP:solvebvp:vertcat1', ml.ml_horzcat('Please concatenate the right-hand side of the BVP ', 'vertically. Transposing.'))
                    rhs = ml.ml_transpose(rhs)
                else:
                    ml.error('CHEBFUN:CHEBOP:solvebvp:rhs', ml.ml_horzcat('The right-hand side does not match the output dimensions ', 'of the operator.'))
            rhs = ml.ml_add(rhs, ml.ml_mtimes(0, residual))
        elif ml.ml_bool((ml.ml_bool(ml.isa(rhs, 'chebfun')) and ml.ml_bool(ml.ml_gt(ml.size(rhs, 2), 1)))):
            rhs = chebmatrix(ml.ml_transpose(ml.mat2cell(rhs)))
            ml.warning('CHEBFUN:CHEBOP:solvebvp:vertcat2', 'Please use vertical concatenation for the right-side data.')
        if ml.ml_bool(ml.isnumeric(u0)):
            if ml.ml_bool(ml.ml_not(ml.all(ml.ml_eq(ml.size(u0), ml.ml_horzcat(numRow, numCol))))):
                if ml.ml_bool(ml.all(ml.ml_eq(ml.size(u0), ml.ml_horzcat(numCol, numRow)))):
                    ml.warning('CHEBFUN:CHEBOP:solvebvp:vertcat3', ml.ml_horzcat('Please concatenate the initial guess of the solution for ', 'the BVP vertically. Transposing.'))
                    u0 = ml.ml_transpose(u0)
                else:
                    ml.error('CHEBFUN:CHEBOP:solvebvp:init', 'Initial guess does not match output dimensions of operator.')
            u0 = ml.ml_add(u0, ml.ml_mtimes(0, residual))
        lengthDom = ml.max(ml.max(ml.length(ml.ml_getfield(L, 'domain')), ml.length(ml.ml_getfield(rhs, 'domain'))), ml.length(ml.ml_getfield(u0, 'domain')))
        pref = ml.ml_dispatch('determineDiscretization', N, lengthDom, pref)
        disc = pref.discretization()
        tech = disc.returnTech()
        techUsed = tech()
        if ml.ml_bool(ml.ml_dispatch('isPeriodicTech', techUsed)):
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'clearPeriodicBCs', N, L)
            N = _out_0
            L = _out_1
            u0 = ml.ml_dispatch('changeTech', u0, tech)
        if ml.ml_bool(ml.all(isLinear)):
            rhs = ml.ml_sub(rhs, residual)
            if ml.ml_bool(ml.ml_dispatch('isPeriodicTech', techUsed)):
                rhs = ml.ml_dispatch('changeTech', rhs, tech)
            _out_0, _out_1 = ml.ml_call_nargout(2, N.solvebvpLinear, L, rhs, ml.ml_getfield(N, 'init'), pref, displayInfo)
            u = _out_0
            info = _out_1
        else:
            if ml.ml_bool(ml.isempty(ml.ml_getfield(N, 'init'))):
                if ml.ml_bool(ml.ml_not(ml.ml_dispatch('isPeriodicTech', techUsed))):
                    u0 = ml.ml_dispatch('fitBCs', L, pref)
                _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.ml_dispatch, 'linearize', N, u0, x)
                L = _out_0
                residual = _out_1
                isLinear = _out_2
                u0 = _out_3
            if ml.ml_bool(ml.ml_dispatch('isPeriodicTech', techUsed)):
                if ml.ml_bool(ml.isa(rhs, 'chebfun')):
                    rhs = chebmatrix(ml.ml_dispatch('changeTech', rhs, tech))
                elif ml.ml_bool(ml.isa(rhs, 'chebmatrix')):
                    rhs = ml.ml_dispatch('changeTech', rhs, tech)
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'solvebvpNonlinear', N, rhs, L, u0, residual, pref, displayInfo)
            u = _out_0
            info = _out_1
            u = ml.ml_dispatch('simplify', u, ml.ml_getfield(pref, 'bvpTol'))
        if ml.ml_bool(ml.ml_dispatch('isPeriodicTech', techUsed)):
            normImag = (lambda f: ml.norm(ml.imag(f), ml.inf))
            if ml.ml_bool(ml.ml_lt(ml.max(ml.cellfun(normImag, ml.ml_getfield(u, 'blocks'))), ml.max(ml.ml_mtimes(ml.ml_getfield(pref, 'bvpTol'), ml.ml_dispatch('vscale', u))))):
                u = ml.real(u)
        ml.warning(warnState)
        info = ml.ml_setfield(info, 'isLinear', isLinear)
        if ml.ml_bool(ml.all(ml.ml_eq(ml.size(u), ml.ml_horzcat(1, 1)))):
            varargout = ml.ml_cell_set(varargout, ml.ml_cell_get(u, 1), 1)
            varargout = ml.ml_cell_set(varargout, info, 2)
        elif ml.ml_bool(ml.ml_eq(_nargout, 1)):
            varargout = ml.ml_cell_set(varargout, u, 1)
        elif ml.ml_bool(ml.ml_eq(_nargout, ml.size(u, 1))):
            _cell_idx = ml.ml_colon(1, _nargout)
            varargout = ml.ml_cell_set(varargout, ml.ml_call_nargout(max(1, ml.ml_int(ml.numel(_cell_idx))), ml.deal, u), _cell_idx)
        elif ml.ml_bool(ml.ml_eq(_nargout, ml.ml_add(ml.size(u, 1), 1))):
            _cell_idx = ml.ml_colon(1, ml.ml_sub(_nargout, 1))
            varargout = ml.ml_cell_set(varargout, ml.ml_call_nargout(max(1, ml.ml_int(ml.numel(_cell_idx))), ml.deal, u), _cell_idx)
            varargout = ml.ml_cell_set(varargout, info, _nargout)
        else:
            ml.error('CHEBFUN:CHEBOP:solvebvp:numberOfOutputs', 'Incorrect number of outputs.')
        return ml.ml_unpack_varargout(varargout, _nargout)

def parseInputs(*_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargin = [list(_varargin)] if _varargin else []
        if varargin is not _UNSET:
            varargin = ml.ml_copy(varargin)
        pref = ml.ml_empty()
        displayInfo = ml.ml_empty()
        pref = ml.ml_empty()
        displayInfo = ml.ml_empty()
        while ml.ml_bool(ml.ml_not(ml.isempty(varargin))):
            if ml.ml_bool(ml.ischar(ml.ml_cell_get(varargin, 1))):
                ml.warning('CHEBFUN:CHEBOP:solvebvp:stringInput', 'String inputs to SOLVEBVP are deprecated.')
                varargin = ml.ml_set(varargin, ml.ml_empty(), 1)
            elif ml.ml_bool(ml.isa(ml.ml_cell_get(varargin, 1), 'cheboppref')):
                pref = ml.ml_cell_get(varargin, 1)
                varargin = ml.ml_set(varargin, ml.ml_empty(), 1)
            elif ml.ml_bool(ml.isa(ml.ml_cell_get(varargin, 1), 'function_handle')):
                displayInfo = ml.ml_cell_get(varargin, 1)
                varargin = ml.ml_set(varargin, ml.ml_empty(), 1)
            else:
                ml.error('CHEBFUN:CHEBOP:solvebvp', 'Unknown input of type %s to SOLVEBVP.', ml.class_(ml.ml_cell_get(varargin, 1)))
        if ml.ml_bool(ml.isempty(pref)):
            pref = cheboppref()
        if ml.ml_bool(ml.isempty(displayInfo)):
            displayInfo = chebop.displayInfo
        return ml.ml_return_n(_nargout, pref, displayInfo)
