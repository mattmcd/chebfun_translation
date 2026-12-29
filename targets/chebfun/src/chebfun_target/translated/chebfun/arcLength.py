"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/arcLength.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def arcLength(f: Any = _UNSET, a: Any = _UNSET, b: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, a, b) if _a is not _UNSET])
    if f is not _UNSET:
        f = ml.ml_copy(f)
    out = ml.ml_empty()
    dom = ml.ml_empty()
    fPrime = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        out = ml.ml_empty()
        return out
    if ml.ml_bool(ml.ml_not(ml.isa(f, 'chebfun'))):
        ml.error('CHEBFUN:CHEBFUN:arcLength:Input', 'The first argument must be a chebfun object.')
    if ml.ml_bool(ml.ml_eq(_nargin, 3)):
        dom = ml.ml_set_cow(dom, a, 1)
        dom = ml.ml_set_cow(dom, b, 2)
    elif ml.ml_bool(ml.ml_eq(_nargin, 2)):
        if ml.ml_bool(ml.ml_ne(ml.max(ml.size(a)), 2)):
            ml.error('CHEBFUN:CHEBFUN:arcLength:Input', 'The second argument must be a 1x2 vector.')
        dom = a
    else:
        dom = ml.ml_horzcat(ml.ml_get(ml.ml_getfield(ml.ml_get(f, 1), 'domain', False), 1), ml.ml_get(ml.ml_getfield(ml.ml_get(f, 1), 'domain', False), ml.ml_end(ml.ml_getfield(ml.ml_get(f, 1), 'domain', False), 0, 1)))
    fPrime = f
    for i in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(f, 'funs')))):
        _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(fPrime, 'funs'), ml.diff(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), i)), i)
        fPrime = ml.ml_setfield(fPrime, 'funs', _nested_tmp)
    if ml.ml_bool(ml.isreal(f)):
        g = ml.sqrt(ml.ml_add(1, ml.ml_power(fPrime, 2)))
        out = ml.sum(g, ml.ml_get(dom, 1), ml.ml_get(dom, 2))
    else:
        out = ml.sum(ml.abs(fPrime), ml.ml_get(dom, 1), ml.ml_get(dom, 2))
    if ml.ml_bool(ml.ml_getfield(ml.ml_get(f, 1), 'isTransposed')):
        out = ml.ml_transpose(out)
    return out
