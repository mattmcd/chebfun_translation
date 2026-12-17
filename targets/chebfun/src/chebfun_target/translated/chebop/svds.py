"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop/svds.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def svds(N: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (N,) if _a is not _UNSET]) + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        if varargin is not _UNSET:
            varargin = ml.ml_copy(varargin)
        varargout = ml.ml_cell()
        if ml.ml_bool((ml.ml_bool(ml.ml_gt(_nargin, 1)) and ml.ml_bool(ml.isa(ml.ml_cell_get(varargin, ml.ml_end(varargin, 0, 1)), 'cheboppref')))):
            prefs = ml.ml_cell_get(varargin, ml.ml_end(varargin, 0, 1))
            isPrefGiven = 1
        else:
            prefs = cheboppref()
            isPrefGiven = 0
        bcType = ml.ml_dispatch('getBCType', N)
        if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.strcmp(bcType, 'bvp'))) and ml.ml_bool(ml.ml_not(ml.strcmp(bcType, 'periodic'))))):
            ml.error('CHEBFUN:CHEBOP:svds:bcs', 'SVDS only supports periodic or endpoint boundary conditions.')
        linCheck = ml.true
        _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.ml_dispatch, 'linearize', N, ml.ml_getfield(N, 'init'), ml.ml_empty(), linCheck)
        L = _out_0
        isLinear = _out_2
        u0 = _out_3
        ml.assert_(ml.all(isLinear), 'CHEBFUN:CHEBOP:svds:nonlinear', ml.ml_horzcat('The input operator appears to be nonlinear.\\n', 'SVDS() supports only linear CHEBOP instances.'))
        prefs = ml.ml_dispatch('determineDiscretization', N, ml.length(ml.ml_getfield(L, 'domain')), prefs)
        disc = prefs.discretization()
        tech = disc.returnTech()
        if ml.ml_bool(ml.ml_dispatch('isPeriodicTech', tech())):
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'clearPeriodicBCs', N, L)
            L = _out_1
        if ml.ml_bool(isPrefGiven):
            varargin = ml.ml_cell_set(varargin, bcType, ml.ml_sub(_nargin, 1))
            varargin = ml.ml_cell_set(varargin, prefs, _nargin)
        else:
            varargin = ml.ml_cell_set(varargin, bcType, _nargin)
            varargin = ml.ml_cell_set(varargin, prefs, ml.ml_add(_nargin, 1))
        _cell_idx = ml.ml_colon(1, _nargout)
        varargout = ml.ml_cell_set(varargout, ml.ml_call_nargout(max(1, ml.ml_int(ml.numel(_cell_idx))), ml.svds, L, *(varargin[0] if varargin else ())), _cell_idx)
        return ml.ml_unpack_varargout(varargout, _nargout)
