"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@singfun/sample.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def sample(f: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargin = [list(_varargin)] if _varargin else []
        varargout = ml.ml_cell()
        _cell_idx = ml.ml_colon(1, _nargout)
        varargout = ml.ml_cell_set(varargout, ml.ml_call_nargout(max(1, ml.ml_int(ml.numel(_cell_idx))), ml.ml_dispatch, 'sample', ml.ml_getfield(f, 'smoothPart'), *(varargin[0] if varargin else ())), _cell_idx)
        if ml.ml_bool(ml.ml_get(ml.ml_getfield(f, 'exponents', False), 1)):
            varargout = ml.ml_cell_set(varargout, ml.ml_times(ml.ml_cell_get(varargout, 1), ml.ml_power(ml.ml_add(1, x), ml.ml_get(ml.ml_getfield(f, 'exponents', False), 1))), 1)
        if ml.ml_bool(ml.ml_get(ml.ml_getfield(f, 'exponents', False), 2)):
            varargout = ml.ml_cell_set(varargout, ml.ml_times(ml.ml_cell_get(varargout, 1), ml.ml_power(ml.ml_sub(1, x), ml.ml_get(ml.ml_getfield(f, 'exponents', False), 2))), 1)
        return ml.ml_unpack_varargout(varargout, _nargout)
