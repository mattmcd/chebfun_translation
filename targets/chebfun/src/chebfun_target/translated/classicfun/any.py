"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@classicfun/any.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def any(f: Any = _UNSET, dim: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, dim) if _a is not _UNSET])
    if f is not _UNSET:
        f = ml.ml_copy(f)
    a = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 2)):
        dim = 1
    if ml.ml_bool(ml.ml_eq(dim, 1)):
        a = ml.any(ml.ml_getfield(f, 'onefun'), 1)
    elif ml.ml_bool(ml.ml_eq(dim, 2)):
        a = f
        a = ml.ml_setfield(a, 'onefun', ml.any(ml.ml_getfield(a, 'onefun'), 2))
    else:
        ml.error('CHEBFUN:CLASSICFUN:any:dim', 'DIM input must be 1 or 2.')
    return a
