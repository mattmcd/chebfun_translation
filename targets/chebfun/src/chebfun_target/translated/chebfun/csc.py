"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/csc.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def csc(F: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    F = ml.compose(F, ml.csc, *(varargin[0] if varargin else ()))
    return F
