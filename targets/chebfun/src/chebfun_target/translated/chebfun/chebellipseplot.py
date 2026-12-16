"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/chebellipseplot.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def chebellipseplot(*_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargin = [list(_varargin)] if _varargin else []
        varargout = ml.ml_cell()
        ml.warning('CHEBFUN:CHEBFUN:chebellipseplot:deprecated', 'CHEBELLIPSEPLOT is deprecated.  Please use PLOTREGION instead.')
        if ml.ml_bool(ml.ml_gt(_nargout, 0)):
            varargout = ml.ml_cell_set(varargout, ml.ml_dispatch('plotregion', *(varargin[0] if varargin else ())), ml.ML_COLON)
        else:
            ml.ml_dispatch('plotregion', *(varargin[0] if varargin else ()))
        return ml.ml_unpack_varargout(varargout, _nargout)
