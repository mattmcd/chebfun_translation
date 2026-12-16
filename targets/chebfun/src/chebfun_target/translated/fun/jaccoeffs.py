"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@fun/jaccoeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def jaccoeffs(f: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    c = ml.ml_empty()
    c = ml.ml_dispatch('jaccoeffs', ml.ml_getfield(f, 'onefun'), *(varargin[0] if varargin else ()))
    return c
