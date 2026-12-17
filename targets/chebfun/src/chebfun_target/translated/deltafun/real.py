"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@deltafun/real.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def real(f: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    f = ml.ml_setfield(f, 'funPart', ml.real(ml.ml_getfield(f, 'funPart')))
    f = ml.ml_setfield(f, 'deltaMag', ml.real(ml.ml_getfield(f, 'deltaMag')))
    f = ml.ml_dispatch('simplifyDeltas', f)
    return f
