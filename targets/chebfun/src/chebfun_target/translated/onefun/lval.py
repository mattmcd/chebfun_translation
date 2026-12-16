"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@onefun/lval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def lval(f: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    out = ml.feval(f, ml.ml_neg(1))
    return out
