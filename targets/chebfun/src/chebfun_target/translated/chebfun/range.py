"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/range.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def range(f: Any = _UNSET, dim: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, dim) if _a is not _UNSET])
    r = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        r = ml.ml_empty()
        return r
    if ml.ml_bool(ml.ml_lt(_nargin, 2)):
        if ml.ml_bool(ml.ml_gt(ml.ml_dispatch('numColumns', f), 1)):
            dim = 1
        else:
            dim = ml.ml_add(1, ml.ml_getfield(ml.ml_get(f, 1), 'isTransposed'))
    if ml.ml_bool(ml.ml_ge(dim, 3)):
        r = ml.ml_mtimes(0, f)
        return r
    r = ml.minandmax(f, ml.ml_empty(), dim)
    if ml.ml_bool(ml.isnumeric(r)):
        r = ml.diff(r)
        if ml.ml_bool(ml.ml_getfield(ml.ml_get(f, 1), 'isTransposed')):
            r = ml.ml_transpose(r)
    else:
        if ml.ml_bool(ml.ml_getfield(ml.ml_get(f, 1), 'isTransposed')):
            r = ml.diff(ml.ml_dispatch('extractColumns', r, ml.ml_colon(1, 2)), 1, 1)
        else:
            r = ml.diff(ml.ml_dispatch('extractColumns', r, ml.ml_colon(1, 2)), 1, 2)
    return r
