"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/atan2d.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def atan2d(*_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    p = ml.ml_empty()
    p = ml.ml_mtimes(ml.ml_mrdivide(180, ml.pi), ml.atan2(*(varargin[0] if varargin else ())))
    return p
