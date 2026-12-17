"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@deltafun/sample.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def sample(f: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargin = [list(_varargin)] if _varargin else []
        values = ml.ml_empty()
        points = ml.ml_empty()
        varargout = ml.ml_empty()
        _cell_idx = ml.ml_colon(1, _nargout)
        varargout = ml.ml_cell_set(varargout, ml.ml_call_nargout(max(1, ml.ml_int(ml.numel(_cell_idx))), ml.ml_dispatch, 'sample', ml.ml_getfield(f, 'funPart'), *(varargin[0] if varargin else ())), _cell_idx)
        return ml.ml_return_n(_nargout, values, points)
