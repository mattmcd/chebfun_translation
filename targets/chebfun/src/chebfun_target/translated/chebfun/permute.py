"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/permute.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def permute(f: Any = _UNSET, order: Any = _UNSET) -> Any:
    tmp = ml.eye(2)
    ml.permute(tmp, order)
    if ml.ml_bool(ml.ml_eq(ml.ml_get(order, 1), 2)):
        f = ml.ml_transpose(f)
    return f
