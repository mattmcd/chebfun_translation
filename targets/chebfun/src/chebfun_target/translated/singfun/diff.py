"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@singfun/diff.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def diff(f: Any = _UNSET, k: Any = _UNSET, dim: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, k, dim) if _a is not _UNSET])
    if f is not _UNSET:
        f = ml.ml_copy(f)
    s = ml.ml_empty()
    t = ml.ml_empty()
    u = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 3)) and ml.ml_bool(ml.ml_ne(dim, 1)))):
        ml.warning('CHEBFUN:SINGFUN:diff:noSupport', 'SINGFUN does not support array-valued objects.')
    if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 2)) or ml.ml_bool(ml.isempty(k)))):
        k = 1
    elif ml.ml_bool(ml.ml_eq(k, 0)):
        return f
    if ml.ml_bool(ml.isempty(f)):
        return f
    while ml.ml_bool(ml.ml_gt(k, 0)):
        k = ml.ml_sub(k, 1)
        s = f
        s = ml.ml_setfield(s, 'smoothPart', ml.diff(ml.ml_getfield(s, 'smoothPart')))
        if ml.ml_bool(ml.ml_get(ml.ml_getfield(f, 'exponents', False), 1)):
            t = f
            t = ml.ml_setfield(t, 'smoothPart', ml.ml_mtimes(ml.ml_getfield(t, 'smoothPart'), ml.ml_get(ml.ml_getfield(t, 'exponents', False), 1)))
            _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(t, 'exponents'), ml.ml_sub(ml.ml_get(ml.ml_getfield(t, 'exponents', False), 1), 1), 1)
            t = ml.ml_setfield(t, 'exponents', _nested_tmp)
            s = ml.ml_add(s, t)
        if ml.ml_bool(ml.ml_get(ml.ml_getfield(f, 'exponents', False), 2)):
            u = f
            u = ml.ml_setfield(u, 'smoothPart', ml.ml_mtimes(ml.ml_getfield(u, 'smoothPart'), ml.ml_neg(ml.ml_get(ml.ml_getfield(u, 'exponents', False), 2))))
            _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(u, 'exponents'), ml.ml_sub(ml.ml_get(ml.ml_getfield(u, 'exponents', False), 2), 1), 2)
            u = ml.ml_setfield(u, 'exponents', _nested_tmp)
            s = ml.ml_add(s, u)
        f = s
    if ml.ml_bool((ml.ml_bool(ml.isa(f, 'singfun')) and ml.ml_bool(ml.ml_dispatch('issmooth', f)))):
        f = ml.ml_getfield(f, 'smoothPart')
    return f
