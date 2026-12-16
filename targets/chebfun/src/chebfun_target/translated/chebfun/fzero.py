"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/fzero.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def fzero(varargout: Any = _UNSET) -> Any:
    varargin = ml.ml_empty()
    ml.error('CHEBFUN:CHEBFUN:roots:deprecated', 'FZERO(F) for CHEBFUN input F is no longer supported. Use ROOTS(F).')
    return varargin
