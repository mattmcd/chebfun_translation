"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@singfun/any.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def any(f: Any = _UNSET, dim: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, dim) if _a is not _UNSET])
    a = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 2)):
        dim = 1
    a = ml.any(ml.ml_getfield(f, 'smoothPart'), dim)
    return a
