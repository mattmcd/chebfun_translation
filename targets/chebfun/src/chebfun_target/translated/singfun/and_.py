"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@singfun/and.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def and_(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    h = ml.ml_empty()
    if ml.ml_bool(ml.isa(f, 'singfun')):
        f = ml.ml_getfield(f, 'smoothPart')
    if ml.ml_bool(ml.isa(g, 'singfun')):
        g = ml.ml_getfield(g, 'smoothPart')
    h = ml.ml_and(f, g)
    return h
