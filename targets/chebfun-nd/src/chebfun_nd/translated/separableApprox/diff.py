"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/diff.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def diff(F: Any = _UNSET, k: Any = _UNSET, dim: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (F, k, dim) if _a is not _UNSET])
    if F is not _UNSET:
        F = ml.ml_copy(F)
    if ml.ml_bool(ml.isempty(F)):
        return F
    if ml.ml_bool(ml.ml_lt(_nargin, 2)):
        k = 1
    if ml.ml_bool(ml.ml_lt(_nargin, 3)):
        dim = 1
    elif ml.ml_bool(ml.ml_ne(ml.numel(dim), 1)):
        ml.error('CHEBFUN:SEPARABLEAPPROX:diff:dim1', 'Dim should be either 1 or 2.')
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.numel(k), 2)) and ml.ml_bool(ml.ml_lt(_nargin, 3)))):
        F = ml.ml_setfield(F, 'cols', ml.diff(ml.ml_getfield(F, 'cols'), ml.ml_get(k, 2)))
        F = ml.ml_setfield(F, 'rows', ml.diff(ml.ml_getfield(F, 'rows'), ml.ml_get(k, 1)))
    elif ml.ml_bool(ml.ml_eq(dim, 1)):
        F = ml.ml_setfield(F, 'cols', ml.diff(ml.ml_getfield(F, 'cols'), k))
    elif ml.ml_bool(ml.ml_eq(dim, 2)):
        F = ml.ml_setfield(F, 'rows', ml.diff(ml.ml_getfield(F, 'rows'), k))
    else:
        ml.error('CHEBFUN:SEPARABLEAPPROX:diff:dim2', 'Can compute derivative in x or y only.')
    return F
