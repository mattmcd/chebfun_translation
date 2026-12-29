"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/tanh.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def tanh(f: Any = _UNSET) -> Any:
    if ml.ml_bool(ml.isempty(f)):
        return f
    f = ml.compose(f, ml.tanh)
    return f
