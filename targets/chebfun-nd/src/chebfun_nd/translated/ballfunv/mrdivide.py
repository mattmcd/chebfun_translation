"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfunv/mrdivide.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mrdivide(V: Any = _UNSET, c: Any = _UNSET) -> Any:
    W = ml.ml_empty()
    W = ml.ml_mtimes(V, ml.ml_mrdivide(1, c))
    return W
