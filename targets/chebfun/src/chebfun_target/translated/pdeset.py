"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/pdeset.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def pdeset(*_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = 0 + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        if varargin is not _UNSET:
            varargin = ml.ml_copy(varargin)
        varargout = ml.ml_cell()
        opts = ml.ml_empty()
        shortNames = ml.ml_empty()
        names = ml.ml_vertcat('Eps      ', 'N        ', 'Plot     ', 'HoldPlot ', 'YLim     ', 'PlotStyle', 'PDEflag  ', 'AdjustBCs', 'ODESolver')
        m = ml.size(names, 1)
        shortNames = ml.cell(m, 1)
        for k in ml.ml_iter(ml.ml_colon(1, m)):
            shortNames = ml.ml_cell_set(shortNames, ml.strtrim(ml.ml_get(names, k, ml.ML_COLON)), k)
        opts = ml.ml_cell()
        pdeOpts = ml.ml_cell()
        if ml.ml_bool(ml.ml_eq(_nargin, 0)):
            if ml.ml_bool(ml.ml_eq(_nargout, 0)):
                ml.odeset()
                ml.fprintf('             Eps: [ positive scalar {1e-6} ]\\n')
                ml.fprintf('               N: [ {NaN} | positive integer  ]\\n')
                ml.fprintf('            Plot: [ on | {off} ]\\n')
                ml.fprintf('        HoldPlot: [ on | {off} ]\\n')
                ml.fprintf('            YLim: [ 2x1 vector | {NaN} ]\\n')
                ml.fprintf("       PlotStyle: [ string | '-']\\n")
                ml.fprintf('         PDEflag: [ vector of logicals {true} ]\\n')
                ml.fprintf('       AdjustBCs: [ logical {true} ]\\n')
                ml.fprintf('       ODESolver: [ {@ode15s} | @ode23t ]\\n')
            else:
                opts = ml.odeset()
                for j in ml.ml_iter(ml.ml_colon(1, m)):
                    setattr(opts, str(ml.ml_cell_get(shortNames, j)), ml.ml_empty())
                varargout = ml.ml_cell_set(varargout, opts, 1)
            return ml.ml_unpack_varargout(varargout, _nargout)
        if ml.ml_bool(ml.isstruct(ml.ml_cell_get(varargin, 1))):
            opts = ml.ml_cell_get(varargin, 1)
            varargin = ml.ml_set_cow(varargin, ml.ml_empty(), 1)
        for k in ml.ml_iter(ml.ml_colon(1, m)):
            namek = ml.ml_cell_get(shortNames, k)
            if ml.ml_bool(ml.isfield(opts, namek)):
                pdeOpts = ml.ml_horzcat(pdeOpts, ml.ml_cell((namek, ml.ml_getfield(opts, str(namek)))))
        k = 1
        while ml.ml_bool(ml.ml_lt(k, ml.length(varargin))):
            if ml.ml_bool(ml.ml_not(ml.any(ml.strcmpi(ml.fieldnames(ml.odeset()), ml.ml_cell_get(varargin, k))))):
                if ml.ml_bool((ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, k), 'Plot')) or ml.ml_bool(ml.strcmpi(ml.ml_cell_get(varargin, k), 'HoldPlot')))):
                    varargin = ml.ml_cell_set(varargin, onoff(ml.ml_cell_get(varargin, ml.ml_add(k, 1))), ml.ml_add(k, 1))
                pdeOpts = ml.ml_horzcat(pdeOpts, ml.ml_get(varargin, ml.ml_colon(k, ml.ml_add(k, 1))))
                varargin = ml.ml_set_cow(varargin, ml.ml_empty(), ml.ml_colon(k, ml.ml_add(k, 1)))
            else:
                k = ml.ml_add(k, 2)
        opts = ml.odeset(opts, *(varargin[0] if varargin else ()))
        for j in ml.ml_iter(ml.ml_colon(1, m)):
            setattr(opts, str(ml.ml_cell_get(shortNames, j)), ml.ml_empty())
        for k in ml.ml_iter(ml.ml_colon(1, ml.length(pdeOpts), 2)):
            for j in ml.ml_iter(ml.ml_colon(1, m)):
                if ml.ml_bool(ml.strcmpi(ml.ml_cell_get(pdeOpts, k), ml.ml_cell_get(shortNames, j))):
                    setattr(opts, str(ml.ml_cell_get(shortNames, j)), ml.ml_cell_get(pdeOpts, ml.ml_add(k, 1)))
                    break
                if ml.ml_bool(ml.ml_eq(j, m)):
                    ml.error('CHEBFUN:pdeset:unknownOption', ml.ml_horzcat('Unrecognized property name ', ml.ml_cell_get(pdeOpts, k), '.'))
        varargout = ml.ml_cell_set(varargout, opts, 1)
        return ml.ml_unpack_varargout(varargout, _nargout)

def onoff(in_: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    if ml.ml_bool(ml.ml_not(ml.ischar(in_))):
        if ml.ml_bool(ml.logical(in_)):
            out = 'on'
        else:
            out = 'off'
    else:
        out = in_
    return out
