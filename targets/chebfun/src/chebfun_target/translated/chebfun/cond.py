"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/cond.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def cond(f: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    s = ml.svd(f, 0)
    out = ml.ml_mrdivide(ml.ml_get(s, 1), ml.ml_get(s, ml.ml_end(s, 0, 1)))
    return out
