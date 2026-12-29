"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/cumprod.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def cumprod(f: Any = _UNSET, dim: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, dim) if _a is not _UNSET])
    g = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        g = ml.exp(ml.cumsum(ml.log(f)))
    else:
        g = ml.exp(ml.cumsum(ml.log(f), dim))
    return g
