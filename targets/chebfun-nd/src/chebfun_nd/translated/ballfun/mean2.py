"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfun/mean2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mean2(f: Any = _UNSET, dims: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, dims) if _a is not _UNSET])
    s = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        dims = ml.ml_horzcat(2, 3)
    s = ml.ml_dispatch('sum2', f, dims)
    dims = ml.sort(dims)
    dim_1 = ml.ml_get(dims, 1)
    dim_2 = ml.ml_get(dims, 2)
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(dim_1, 2)) and ml.ml_bool(ml.ml_eq(dim_2, 3)))):
        s = ml.ml_mrdivide(s, ml.ml_mtimes(4, ml.pi))
    elif ml.ml_bool((ml.ml_bool(ml.ml_eq(dim_1, 1)) and ml.ml_bool(ml.ml_eq(dim_2, 2)))):
        s = ml.ml_mrdivide(ml.ml_mtimes(3, s), ml.ml_mtimes(2, ml.pi))
    elif ml.ml_bool((ml.ml_bool(ml.ml_eq(dim_1, 1)) and ml.ml_bool(ml.ml_eq(dim_2, 3)))):
        s = ml.ml_mrdivide(ml.ml_mtimes(3, s), 2)
    else:
        ml.error('CHEBFUN:BALLFUN:mean2:dim', 'Unrecognized input.')
    return s
