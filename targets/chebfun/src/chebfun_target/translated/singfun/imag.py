"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@singfun/imag.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def imag(f: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if ml.ml_bool(ml.isempty(f)):
        return f
    f = ml.ml_setfield(f, 'smoothPart', ml.imag(ml.ml_getfield(f, 'smoothPart')))
    if ml.ml_bool(ml.ml_dispatch('issmooth', f)):
        f = ml.ml_getfield(f, 'smoothPart')
    return f
