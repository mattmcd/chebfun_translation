"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/cumsum.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def cumsum(f: Any = _UNSET, dim: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, dim) if _a is not _UNSET])
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if ml.ml_bool(ml.isempty(f)):
        f = ml.ml_empty()
        return f
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        dim = 1
    if ml.ml_bool(ml.ml_eq(dim, 1)):
        f = ml.ml_setfield(f, 'cols', ml.cumsum(ml.ml_getfield(f, 'cols')))
    elif ml.ml_bool(ml.ml_eq(dim, 2)):
        f = ml.ml_setfield(f, 'rows', ml.cumsum(ml.ml_getfield(f, 'rows')))
    elif ml.ml_bool(ml.ml_eq(dim, 3)):
        f = ml.ml_setfield(f, 'tubes', ml.cumsum(ml.ml_getfield(f, 'tubes')))
    else:
        ml.error('CHEBFUN:CHEBFUN3:cumsum:dim', 'Integration direction must be x, y, or z.')
    return f
