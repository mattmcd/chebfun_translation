"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/any.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def any(f: Any = _UNSET, dim: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, dim) if _a is not _UNSET])
    a = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 2)):
        dim = 1
    if ml.ml_bool((ml.ml_bool(ml.ml_ne(dim, 1)) and ml.ml_bool(ml.ml_ne(dim, 2)))):
        ml.error('CHEBFUN:CHEBFUN:any:dim', 'DIM input must be 1 or 2.')
    isTransposed = ml.ml_getfield(f, 'isTransposed')
    if ml.ml_bool(isTransposed):
        f = ml.ml_transpose(f)
        dim = ml.ml_add(ml.mod(dim, 2), 1)
    if ml.ml_bool(ml.ml_eq(dim, 1)):
        a = anyDim1(f)
    else:
        a = anyDim2(f)
    if ml.ml_bool(isTransposed):
        a = ml.ml_transpose(a)
    return a

def anyDim1(f: Any = _UNSET) -> Any:
    a = ml.ml_empty()
    a = ml.any(ml.ml_getfield(f, 'pointValues'))
    k = 1
    while ml.ml_bool((ml.ml_bool(ml.ml_not(ml.all(a))) and ml.ml_bool(ml.ml_le(k, ml.numel(ml.ml_getfield(f, 'funs')))))):
        a = ml.ml_or(a, ml.any(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), k)))
        k = ml.ml_add(k, 1)
    return a

def anyDim2(f: Any = _UNSET) -> Any:
    a = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        a = f
        return a
    f = ml.ml_dispatch('thresholdBreakpointValues', f)
    a = ml.ml_dispatch('addBreaksAtRoots', f)
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(a, 'funs')), 1)):
        _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(a, 'funs'), ml.any(ml.ml_cell_get(ml.ml_getfield(a, 'funs', False), k), 2), k)
        a = ml.ml_setfield(a, 'funs', _nested_tmp)
    a = ml.ml_setfield(a, 'pointValues', ml.any(ml.any(ml.ml_getfield(a, 'pointValues'), 3), 2))
    a = ml.ml_dispatch('merge', a)
    return a
