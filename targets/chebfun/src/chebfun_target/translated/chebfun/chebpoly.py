"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/chebpoly.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def chebpoly(*_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    out = ml.ml_empty()
    ml.warning('CHEBFUN:CHEBFUN:chebpoly:deprecated', 'CHEBPOLY is deprecated. Please use CHEBCOEFFS instead.')
    ml.warning('off', 'CHEBFUN:CHEBFUN:chebpoly:deprecated')
    out = ml.ml_transpose(ml.flipud(ml.chebcoeffs(*(varargin[0] if varargin else ()))))
    return out
