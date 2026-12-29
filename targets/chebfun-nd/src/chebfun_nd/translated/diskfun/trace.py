"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfun/trace.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def trace(f: Any = _UNSET) -> Any:
    tr = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        tr = ml.ml_empty()
        return tr
    tr = ml.sum(ml.feval(f, ml.ml_mrdivide(ml.pi, 4), ':'))
    return tr
