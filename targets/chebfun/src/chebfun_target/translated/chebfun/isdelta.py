"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/isdelta.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def isdelta(f: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    out = ml.any(ml.cellfun((lambda f: ml.ml_dispatch('isdelta', f)), ml.ml_getfield(f, 'funs')))
    return out
