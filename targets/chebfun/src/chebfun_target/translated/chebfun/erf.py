"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/erf.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def erf(F: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    if ml.ml_bool(ml.ml_not(ml.isreal(F))):
        ml.error('CHEBFUN:CHEBFUN:erf:notreal', 'Input must be real.')
    F = ml.compose(F, ml.erf, *(varargin[0] if varargin else ()))
    return F
