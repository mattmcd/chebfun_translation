"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@singfun/flipud.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def flipud(f: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    f = ml.ml_setfield(f, 'smoothPart', ml.flipud(ml.ml_getfield(f, 'smoothPart')))
    f = ml.ml_setfield(f, 'exponents', ml.fliplr(ml.ml_getfield(f, 'exponents')))
    return f
