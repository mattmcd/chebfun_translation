"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@deltafun/abs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def abs(f: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    if f is not _UNSET:
        f = ml.ml_copy(f)
    f = ml.ml_setfield(f, 'funPart', ml.abs(ml.ml_getfield(f, 'funPart'), *(varargin[0] if varargin else ())))
    f = ml.ml_setfield(f, 'deltaMag', ml.abs(ml.ml_getfield(f, 'deltaMag')))
    return f
