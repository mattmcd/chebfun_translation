"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfun/rotate.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def rotate(h: Any = _UNSET, alpha: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (h, alpha) if _a is not _UNSET])
    f = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        alpha = 0
    f = ml.circshift(h, alpha)
    return f
