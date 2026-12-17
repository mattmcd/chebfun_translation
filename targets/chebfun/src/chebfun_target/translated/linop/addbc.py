"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@linop/addbc.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def addbc(L: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    L = L.addConstraint(*(varargin[0] if varargin else ()))
    return L
