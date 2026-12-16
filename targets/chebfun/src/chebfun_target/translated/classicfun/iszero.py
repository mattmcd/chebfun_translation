"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@classicfun/iszero.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def iszero(f: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        out = ml.true
    else:
        out = ml.ml_dispatch('iszero', ml.ml_getfield(f, 'onefun'))
    return out
