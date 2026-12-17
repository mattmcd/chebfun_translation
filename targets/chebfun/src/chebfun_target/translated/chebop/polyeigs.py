"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop/polyeigs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def polyeigs(*_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = 0 + len(_varargin)
        varargin = [list(_varargin)] if _varargin else []
        varargout = ml.ml_cell()
        isChebop = ml.cellfun((lambda v: ml.isa(v, 'chebop')))
        if ml.ml_bool((ml.ml_bool(ml.ml_gt(_nargin, 2)) and ml.ml_bool(ml.any(ml.ml_get(isChebop, ml.ml_colon(3, ml.ml_end(isChebop, 0, 1))))))):
            ml.error('CHEBFUN:CHEBOP:polyeigs:notSupported', 'CHEBOP/POLYEIGS() is not currently supported.')
        else:
            _cell_idx = ml.ml_colon(1, _nargout)
            varargout = ml.ml_cell_set(varargout, ml.ml_call_nargout(max(1, ml.ml_int(ml.numel(_cell_idx))), ml.eigs, *(varargin[0] if varargin else ())), _cell_idx)
        return ml.ml_unpack_varargout(varargout, _nargout)
