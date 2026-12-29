"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/isempty.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def isempty(f: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    out = (ml.ml_bool(ml.isempty(ml.ml_getfield(f, 'cols'))) and ml.ml_bool(ml.isempty(ml.ml_getfield(f, 'rows'))))
    return out
