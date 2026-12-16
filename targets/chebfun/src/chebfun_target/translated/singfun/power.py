"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@singfun/power.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def power(f: Any = _UNSET, b: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    f = ml.ml_dispatch('extractBoundaryRoots', f)
    f = ml.ml_setfield(f, 'exponents', ml.ml_mtimes(b, ml.ml_getfield(f, 'exponents')))
    f = ml.ml_setfield(f, 'smoothPart', ml.ml_power(ml.ml_getfield(f, 'smoothPart'), b))
    f = ml.ml_dispatch('simplifyExponents', f)
    return f
