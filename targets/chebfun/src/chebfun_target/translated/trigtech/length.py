"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/length.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def length(f: Any = _UNSET) -> Any:
    len_ = ml.ml_empty()
    len_ = ml.size(ml.ml_getfield(f, 'values'), 1)
    return len_
