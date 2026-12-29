"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/cumsum2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def cumsum2(f: Any = _UNSET, dims: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, dims) if _a is not _UNSET])
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if ml.ml_bool(ml.isempty(f)):
        f = ml.ml_empty()
        return f
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        dims = ml.ml_horzcat(1, 2)
    if ml.ml_bool(ml.ml_ne(ml.numel(dims), 2)):
        ml.error('CHEBFUN:CHEBFUN3:cumsum2:dims', 'Dims should have 2 entries.')
    if ml.ml_bool(ml.ismember(1, dims)):
        f = ml.ml_setfield(f, 'cols', ml.cumsum(ml.ml_getfield(f, 'cols')))
    if ml.ml_bool(ml.ismember(2, dims)):
        f = ml.ml_setfield(f, 'rows', ml.cumsum(ml.ml_getfield(f, 'rows')))
    if ml.ml_bool(ml.ismember(3, dims)):
        f = ml.ml_setfield(f, 'tubes', ml.cumsum(ml.ml_getfield(f, 'tubes')))
    return f
