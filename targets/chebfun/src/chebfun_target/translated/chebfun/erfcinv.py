"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/erfcinv.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def erfcinv(F: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    if ml.ml_bool(ml.ml_not(ml.isreal(F))):
        ml.error('CHEBFUN:CHEBFUN:erfcinv:notreal', 'Input must be real.')
    F = ml.compose(F, ml.erfcinv, *(varargin[0] if varargin else ()))
    return F
