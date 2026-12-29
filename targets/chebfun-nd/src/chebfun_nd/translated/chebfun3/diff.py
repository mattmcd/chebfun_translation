"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/diff.m via matlab-backends (NumPy)."""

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
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        k = 1
        dim = 1
    if ml.ml_bool(ml.ml_eq(_nargin, 2)):
        if ml.ml_bool(ml.ml_eq(ml.numel(k), 1)):
            dim = 1
    elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 3)) and ml.ml_bool(ml.ml_ne(ml.numel(dim), 1)))) and ml.ml_bool(ml.ml_ne(ml.numel(dim), 2)))):
        ml.error('CHEBFUN:CHEBFUN3:diff:dim', 'Dim should have either 1 or 2 entries.')
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.numel(k), 3)) and ml.ml_bool(ml.ml_lt(_nargin, 3)))):
        F = ml.ml_setfield(F, 'cols', ml.diff(ml.ml_getfield(F, 'cols'), ml.ml_get(k, 1)))
        F = ml.ml_setfield(F, 'rows', ml.diff(ml.ml_getfield(F, 'rows'), ml.ml_get(k, 2)))
        F = ml.ml_setfield(F, 'tubes', ml.diff(ml.ml_getfield(F, 'tubes'), ml.ml_get(k, 3)))
    elif ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.numel(k), 2)) and ml.ml_bool(ml.ml_eq(_nargin, 3)))) and ml.ml_bool(ml.ml_eq(ml.numel(k), ml.numel(dim))))):
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ismember, 1, dim)
        is1 = _out_0
        loc1 = _out_1
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ismember, 2, dim)
        is2 = _out_0
        loc2 = _out_1
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.ismember, 3, dim)
        is3 = _out_0
        loc3 = _out_1
        if ml.ml_bool(is1):
            k1 = ml.ml_get(k, loc1)
            F = ml.ml_setfield(F, 'cols', ml.diff(ml.ml_getfield(F, 'cols'), k1))
        if ml.ml_bool(is2):
            k2 = ml.ml_get(k, loc2)
            F = ml.ml_setfield(F, 'rows', ml.diff(ml.ml_getfield(F, 'rows'), k2))
        if ml.ml_bool(is3):
            k3 = ml.ml_get(k, loc3)
            F = ml.ml_setfield(F, 'tubes', ml.diff(ml.ml_getfield(F, 'tubes'), k3))
    elif ml.ml_bool(ml.ml_eq(dim, 1)):
        F = ml.ml_setfield(F, 'cols', ml.diff(ml.ml_getfield(F, 'cols'), k))
    elif ml.ml_bool(ml.ml_eq(dim, 2)):
        F = ml.ml_setfield(F, 'rows', ml.diff(ml.ml_getfield(F, 'rows'), k))
    elif ml.ml_bool(ml.ml_eq(dim, 3)):
        F = ml.ml_setfield(F, 'tubes', ml.diff(ml.ml_getfield(F, 'tubes'), k))
    else:
        ml.error('CHEBFUN:CHEBFUN3s:diff:dim', 'Can compute derivative in x, y or z only.')
    return F
