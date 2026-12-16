"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/resampling.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def resampling(*_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargin = [list(_varargin)] if _varargin else []
        varargout = ml.ml_cell()
        ml.error('CHEBFUN:resampling:deprecated', ml.ml_horzcat("The syntax 'resampling on' is no longer supported.\\n", "See the section on refinementFunction in 'help chebtech.techPref' for details."))
        return ml.ml_unpack_varargout(varargout, _nargout)
