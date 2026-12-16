"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebcolloc1/toValues.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def toValues(disc: Any = _UNSET, f: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    fx = ml.ml_empty()
    if ml.ml_bool(ml.isnumeric(f)):
        fx = f
        return fx
    x = ml.ml_dispatch('functionPoints', disc)
    fx = ml.ml_get(f, x)
    return fx
