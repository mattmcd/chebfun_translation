"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2/diffx.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def diffx(f: Any = _UNSET, n: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, n) if _a is not _UNSET])
    g = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        n = 1
    g = ml.diff(f, n, 2)
    return g
