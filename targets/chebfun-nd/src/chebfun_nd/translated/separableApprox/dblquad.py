"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/dblquad.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def dblquad(f: Any = _UNSET, a: Any = _UNSET, b: Any = _UNSET, c: Any = _UNSET, d: Any = _UNSET, *_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    I = ml.ml_empty()
    I = ml.ml_dispatch('quad2d', f, a, b, c, d)
    return I
