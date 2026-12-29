"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/cumsum3.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def cumsum3(f: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if ml.ml_bool(ml.isempty(f)):
        f = ml.ml_empty()
        return f
    f = ml.ml_setfield(f, 'cols', ml.cumsum(ml.ml_getfield(f, 'cols')))
    f = ml.ml_setfield(f, 'rows', ml.cumsum(ml.ml_getfield(f, 'rows')))
    f = ml.ml_setfield(f, 'tubes', ml.cumsum(ml.ml_getfield(f, 'tubes')))
    return f
