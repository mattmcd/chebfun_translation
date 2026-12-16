"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/fracInt.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def fracInt(*_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargin = [list(_varargin)] if _varargin else []
        varargout = ml.ml_cell()
        ml.error('CHEBFUN:TRIGTECH:fracInt:noSupport', 'Fractional integrals of TRIGTECH objects are not yet supported.')
        return ml.ml_unpack_varargout(varargout, _nargout)
