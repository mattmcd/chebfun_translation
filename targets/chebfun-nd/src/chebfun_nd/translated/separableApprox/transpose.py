"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/transpose.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def transpose(f: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if ml.ml_bool(ml.isempty(f)):
        return f
    temp = ml.ml_getfield(f, 'cols')
    f = ml.ml_setfield(f, 'cols', ml.ml_getfield(f, 'rows'))
    f = ml.ml_setfield(f, 'rows', temp)
    f = ml.ml_setfield(f, 'domain', ml.ml_horzcat(ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_colon(3, 4)), ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_colon(1, 2))))
    return f
