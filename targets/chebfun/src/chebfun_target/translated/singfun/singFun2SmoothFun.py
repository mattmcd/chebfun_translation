"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@singfun/singFun2SmoothFun.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def singFun2SmoothFun(f: Any = _UNSET) -> Any:
    if ml.ml_bool(ml.ml_dispatch('issmooth', f)):
        f = ml.ml_getfield(f, 'smoothPart')
    return f
