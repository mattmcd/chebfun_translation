"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/var.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def var(f: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    if ml.ml_bool(ml.ml_not(ml.ml_getfield(ml.ml_get(f, 1), 'isTransposed'))):
        Y = ml.ml_sub(f, ml.mean(f))
        out = ml.mean(ml.ml_times(Y, ml.conj(Y)))
    else:
        out = ml.ml_transpose(ml.var(ml.ml_transpose(f)))
    return out
