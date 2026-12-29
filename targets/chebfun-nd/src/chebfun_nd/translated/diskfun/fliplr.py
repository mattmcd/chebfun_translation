"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@diskfun/fliplr.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def fliplr(g: Any = _UNSET) -> Any:
    if g is not _UNSET:
        g = ml.ml_copy(g)
    f = ml.ml_empty()
    if ml.ml_bool(ml.isempty(g)):
        return f
    f = g
    f = ml.ml_setfield(f, 'cols', ml.flipud(ml.ml_getfield(g, 'cols')))
    f = ml.ml_setfield(f, 'rows', ml.flipud(ml.ml_getfield(g, 'rows')))
    return f
