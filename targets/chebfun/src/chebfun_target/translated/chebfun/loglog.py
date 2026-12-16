"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/loglog.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def loglog(*_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargin = [list(_varargin)] if _varargin else []
        varargout = ml.ml_cell()
        h = ml.plot(*(varargin[0] if varargin else ()))
        ml.set(gca, 'XScale', 'log', 'YScale', 'log')
        if ml.ml_bool(ml.ml_gt(_nargout, 0)):
            varargout = ml.ml_cell((h,))
        return ml.ml_unpack_varargout(varargout, _nargout)
