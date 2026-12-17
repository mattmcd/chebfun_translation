"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop/mldivide.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
cheboppref = LazySymbol('chebfun_target.prefs', 'cheboppref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mldivide(N: Any = _UNSET, rhs: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (N, rhs) if _a is not _UNSET]) + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        varargout = ml.ml_cell()
        isIVP = (ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(N, 'lbc')))) and ml.ml_bool(ml.isempty(ml.ml_getfield(N, 'rbc'))))) and ml.ml_bool(ml.isempty(ml.ml_getfield(N, 'bc'))))) or ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isempty(ml.ml_getfield(N, 'lbc'))) and ml.ml_bool(ml.ml_not(ml.isempty(ml.ml_getfield(N, 'rbc')))))) and ml.ml_bool(ml.isempty(ml.ml_getfield(N, 'bc'))))))
        if ml.ml_bool(ml.ml_lt(_nargin, 3)):
            pref = cheboppref()
        else:
            pref = ml.ml_cell_get(varargin, 1)
        ivpSolver = ml.func2str(ml.ml_getfield(pref, 'ivpSolver'))
        if ml.ml_bool((ml.ml_bool(isIVP) and ml.ml_bool(ml.ml_not(ml.isempty(ml.strfind(ivpSolver, 'chebfun.ode')))))):
            _cell_idx = ml.ml_colon(1, _nargout)
            varargout = ml.ml_cell_set(varargout, ml.ml_call_nargout(max(1, ml.ml_int(ml.numel(_cell_idx))), ml.ml_dispatch, 'solveivp', N, rhs, pref, *(varargin[0] if varargin else ())), _cell_idx)
        else:
            _cell_idx = ml.ml_colon(1, _nargout)
            varargout = ml.ml_cell_set(varargout, ml.ml_call_nargout(max(1, ml.ml_int(ml.numel(_cell_idx))), ml.ml_dispatch, 'solvebvp', N, rhs, *(varargin[0] if varargin else ())), _cell_idx)
        return ml.ml_unpack_varargout(varargout, _nargout)
