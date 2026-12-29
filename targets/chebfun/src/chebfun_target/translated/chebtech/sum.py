"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/sum.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def sum(f: Any = _UNSET, dim: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, dim) if _a is not _UNSET])
    if f is not _UNSET:
        f = ml.ml_copy(f)
    out = ml.ml_empty()
    c = ml.ml_empty()
    n = ml.size(ml.ml_getfield(f, 'coeffs'), 1)
    if ml.ml_bool((ml.ml_bool(ml.ml_gt(_nargin, 1)) and ml.ml_bool(ml.ml_eq(dim, 2)))):
        f = ml.ml_setfield(f, 'coeffs', ml.sum(ml.ml_getfield(f, 'coeffs'), dim))
        out = f
        return out
    if ml.ml_bool(ml.isempty(f)):
        out = ml.ml_empty()
        return out
    elif ml.ml_bool(ml.ml_eq(n, 1)):
        out = ml.ml_mtimes(2, ml.ml_getfield(f, 'coeffs'))
        return out
    c = ml.ml_getfield(f, 'coeffs')
    c = ml.ml_set_cow(c, 0, ml.ml_colon(2, ml.ml_end(c, 0, 2), 2), ml.ML_COLON)
    out = ml.ml_mtimes(ml.ml_horzcat(2, 0, ml.ml_rdivide(2, ml.ml_sub(1, ml.ml_power(ml.ml_colon(2, ml.ml_sub(n, 1)), 2)))), c)
    return out
