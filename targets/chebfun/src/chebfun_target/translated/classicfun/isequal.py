"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@classicfun/isequal.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def isequal(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    out = (ml.ml_bool(ml.all(ml.ml_eq(ml.ml_getfield(f, 'domain'), ml.ml_getfield(g, 'domain')))) and ml.ml_bool(ml.isequal(ml.ml_getfield(f, 'onefun'), ml.ml_getfield(g, 'onefun'))))
    return out
