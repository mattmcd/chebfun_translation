"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop2/subsasgn.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def subsasgn(f: Any = _UNSET, index: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargin = [list(_varargin)] if _varargin else []
        varargout = ml.ml_cell()
        idx = ml.ml_getfield(ml.ml_get(index, 1), 'subs')
        vin = ml.ml_cell_get(varargin, ml.ML_COLON)
        _switch_val = ml.ml_getfield(ml.ml_get(index, 1), 'type')
        if ml.ml_switch_match(_switch_val, '.'):
            if ml.ml_bool(ml.ischar(idx)):
                varargout = ml.ml_cell((ml.set(f, idx, vin),))
            else:
                ml.error('CHEBFUN:CHEBOP2:subsasgn:UnexpectedType', 'Chebop2 properties are string arrays.')
        return ml.ml_unpack_varargout(varargout, _nargout)
