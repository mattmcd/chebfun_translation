"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/constructODEsol.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def constructODEsol(solver: Any = _UNSET, odefun: Any = _UNSET, tspan: Any = _UNSET, uinit: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (solver, odefun, tspan, uinit) if _a is not _UNSET]) + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        if tspan is not _UNSET:
            tspan = ml.ml_copy(tspan)
        varargout = ml.ml_cell()
        sol = ml.ml_empty()
        if ml.ml_bool((ml.ml_bool(ml.ml_gt(_nargin, 4)) and ml.ml_bool(ml.isfield(ml.ml_cell_get(varargin, 1), 'restartSolver')))):
            restartSolver = ml.ml_getfield(ml.ml_cell_get(varargin, 1), 'restartSolver')
        else:
            restartSolver = ml.true
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.length(tspan), 2)) or ml.ml_bool(ml.ml_not(restartSolver)))):
            sol = ml.ml_get(solver, odefun, tspan, uinit, ml.ml_cell_get(varargin, ml.ML_COLON))
            if ml.ml_bool((ml.ml_bool(ml.isfield(sol, 'ie')) and ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(sol, 'ie')))))):
                oldEnd = ml.ml_get(tspan, 2)
                tspan = ml.ml_set_cow(tspan, ml.ml_getfield(sol, 'xe'), 2)
                solFun = chebfun.odesol(sol, tspan, *(varargin[0] if varargin else ()))
                nanFun = chebfun(ml.ml_nan(1, ml.size(ml.ml_getfield(sol, 'y'), 1)), ml.ml_horzcat(ml.ml_get(tspan, 2), oldEnd))
                joinedFun = ml.join(solFun, nanFun)
                if ml.ml_bool(ml.ml_eq(_nargout, 1)):
                    varargout = ml.ml_cell_set(varargout, joinedFun, 1)
                else:
                    timeFun = ml.join(chebfun(ml.ml_vertcat(ml.ml_get(tspan, 1), ml.ml_get(tspan, 2)), ml.ml_horzcat(ml.ml_get(tspan, 1), ml.ml_get(tspan, 2))), chebfun(ml.ml_vertcat(ml.ml_get(tspan, 2), oldEnd), ml.ml_horzcat(ml.ml_get(tspan, 2), oldEnd)))
                    varargout = ml.ml_cell_set(varargout, timeFun, 1)
                    varargout = ml.ml_cell_set(varargout, joinedFun, 2)
            else:
                _cell_idx = ml.ml_colon(1, _nargout)
                varargout = ml.ml_cell_set(varargout, ml.ml_call_nargout(ml.ml_nargout_count(_cell_idx), chebfun.odesol, sol, tspan, *(varargin[0] if varargin else ())), _cell_idx)
        else:
            numPieces = ml.ml_sub(ml.length(tspan), 1)
            if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isempty(varargin))) and ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(ml.ml_cell_get(varargin, 1), 'Events')))))):
                eventDetectionOn = ml.true
                sol = ml.ml_set_cow(sol, ml.struct('solver', '', 'extdata', ml.struct(), 'x', ml.ml_empty(), 'y', ml.ml_empty(), 'stats', ml.struct(), 'idata', ml.struct(), 'xe', ml.ml_empty(), 'ye', ml.ml_empty(), 'ie', ml.ml_empty()), numPieces)
            else:
                eventDetectionOn = ml.false
                sol = ml.ml_set_cow(sol, ml.struct('solver', '', 'extdata', ml.struct(), 'x', ml.ml_empty(), 'y', ml.ml_empty(), 'stats', ml.struct(), 'idata', ml.struct()), numPieces)
            solverStopped = ml.false
            for k in ml.ml_iter(ml.ml_colon(1, numPieces)):
                sol = ml.ml_set_cow(sol, ml.ml_get(solver, odefun, ml.ml_get(tspan, ml.ml_colon(k, ml.ml_add(k, 1))), uinit, ml.ml_cell_get(varargin, ml.ML_COLON)), k)
                if ml.ml_bool((ml.ml_bool(eventDetectionOn) and ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(ml.ml_get(sol, k), 'ie')))))):
                    solverStopped = ml.true
                    break
                else:
                    uinit = ml.ml_get(ml.ml_getfield(ml.ml_get(sol, k), 'y', False), ml.ML_COLON, ml.ml_end(ml.ml_getfield(ml.ml_get(sol, k), 'y', False), 1, 2))
            if ml.ml_bool(ml.ml_not(solverStopped)):
                _cell_idx = ml.ml_colon(1, _nargout)
                varargout = ml.ml_cell_set(varargout, ml.ml_call_nargout(ml.ml_nargout_count(_cell_idx), chebfun.odesol, sol, tspan, *(varargin[0] if varargin else ())), _cell_idx)
            else:
                oldEnd = ml.ml_get(tspan, ml.ml_end(tspan, 0, 1))
                tspan = ml.ml_get(tspan, ml.ml_colon(1, ml.ml_add(k, 1)))
                tspan = ml.ml_set_cow(tspan, ml.ml_getfield(ml.ml_get(sol, k), 'xe'), ml.ml_end(tspan, 0, 1))
                _out_0, _out_1 = ml.ml_call_nargout(2, chebfun.odesol, ml.ml_get(sol, ml.ml_colon(1, k)), tspan, *(varargin[0] if varargin else ()))
                timeFun = _out_0
                solFun = _out_1
                nanFun = chebfun(ml.ml_nan(1, ml.size(ml.ml_getfield(ml.ml_get(sol, 1), 'y'), 1)), ml.ml_horzcat(ml.ml_get(tspan, ml.ml_end(tspan, 0, 1)), oldEnd))
                joinedFun = ml.join(solFun, nanFun)
                if ml.ml_bool(ml.ml_eq(_nargout, 1)):
                    varargout = ml.ml_cell_set(varargout, joinedFun, 1)
                else:
                    timeFun = ml.join(timeFun, chebfun(ml.ml_vertcat(ml.ml_get(tspan, 2), oldEnd), ml.ml_horzcat(ml.ml_get(tspan, 2), oldEnd)))
                    varargout = ml.ml_cell_set(varargout, timeFun, 1)
                    varargout = ml.ml_cell_set(varargout, joinedFun, 2)
        return ml.ml_unpack_varargout(varargout, _nargout)
