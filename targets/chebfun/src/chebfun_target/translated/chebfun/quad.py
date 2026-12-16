"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/quad.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def quad(varargout: Any = _UNSET) -> Any:
    varargin = ml.ml_empty()
    ml.error('CHEBFUN:CHEBFUN:quad:deprecated', 'QUAD(F) for CHEBFUN input F is no longer supported. Use INTEGRAL(F).')
    return varargin
