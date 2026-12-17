"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/pde15s.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
pdeset = LazySymbol('chebfun_target.translated.pdeset', 'pdeset')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def pde15s(*_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = 0 + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        if varargin is not _UNSET:
            varargin = ml.ml_copy(varargin)
        varargout = ml.ml_cell()
        optsPassed = ml.false
        for k in ml.ml_iter(ml.ml_colon(1, _nargin)):
            if ml.ml_bool((ml.ml_bool(ml.isstruct(ml.ml_cell_get(varargin, k))) and ml.ml_bool(ml.isfield(ml.ml_cell_get(varargin, k), 'ODESolver')))):
                _nested_tmp = ml.ml_setfield(ml.ml_cell_get(varargin, k), 'ODESolver', ml.ode15s)
                varargin = ml.ml_cell_set(varargin, _nested_tmp, k)
                optsPassed = ml.true
                break
        if ml.ml_bool(ml.ml_not(optsPassed)):
            opts = pdeset('ODESolver', ml.ode15s)
            varargin = ml.ml_cell_set(varargin, opts, ml.ml_add(ml.ml_end(varargin, 0, 1), 1))
        _cell_idx = ml.ml_colon(1, _nargout)
        varargout = ml.ml_cell_set(varargout, ml.ml_call_nargout(max(1, ml.ml_int(ml.numel(_cell_idx))), ml.ml_dispatch, 'pdeSolve', *(varargin[0] if varargin else ())), _cell_idx)
        return ml.ml_unpack_varargout(varargout, _nargout)
