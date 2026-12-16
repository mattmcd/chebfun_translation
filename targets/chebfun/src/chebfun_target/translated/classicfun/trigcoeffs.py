"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@classicfun/trigcoeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def trigcoeffs(f: Any = _UNSET, N: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, N) if _a is not _UNSET])
    out = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        N = ml.length(f)
    out = ml.ml_dispatch('trigcoeffs', ml.ml_getfield(f, 'onefun'), N)
    return out
