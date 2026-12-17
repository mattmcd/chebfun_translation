"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@linop/mldivide.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mldivide(L: Any = _UNSET, f: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    u = ml.ml_empty()
    u = ml.linsolve(L, f, *(varargin[0] if varargin else ()))
    return u
