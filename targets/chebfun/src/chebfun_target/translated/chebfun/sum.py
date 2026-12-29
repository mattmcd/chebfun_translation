"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/sum.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def sum(F: Any = _UNSET, a: Any = _UNSET, b: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (F, a, b) if _a is not _UNSET])
    out = ml.ml_empty()
    if ml.ml_bool(ml.ml_getfield(ml.ml_get(F, 1), 'isTransposed')):
        dim = 2
    else:
        dim = 1
    doSubDomain = 0
    if ml.ml_bool(ml.ml_eq(_nargin, 3)):
        doSubDomain = 1
    elif ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 2)) and ml.ml_bool(ml.ml_eq(ml.numel(a), 2)))):
        b = ml.ml_get(a, 2)
        a = ml.ml_get(a, 1)
        doSubDomain = 1
    elif ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 2)) and ml.ml_bool(ml.ml_eq(ml.numel(a), 1)))):
        dim = a
    if ml.ml_bool(ml.isempty(F)):
        if ml.ml_bool(ml.xor(ml.ml_getfield(ml.ml_get(F, 1), 'isTransposed'), ml.ml_eq(dim, 2))):
            out = F
        else:
            out = 0
        return out
    out = ml.cell(1, ml.numel(F))
    if ml.ml_bool(ml.xor(ml.ml_getfield(ml.ml_get(F, 1), 'isTransposed'), ml.ml_eq(dim, 2))):
        out = sumColumns(F)
    elif ml.ml_bool(doSubDomain):
        for k in ml.ml_iter(ml.ml_colon(1, ml.numel(F))):
            out = ml.ml_cell_set(out, sumSubDom(ml.ml_get(F, k), a, b), k)
        out = ml.ml_array(ml.ml_cell_get(out, ml.ML_COLON))
        if ml.ml_bool(ml.ml_getfield(ml.ml_get(F, 1), 'isTransposed')):
            out = ml.ml_transpose(out)
    else:
        for k in ml.ml_iter(ml.ml_colon(1, ml.numel(F))):
            out = ml.ml_cell_set(out, sumFullDom(ml.ml_get(F, k)), k)
        out = ml.ml_array(ml.ml_cell_get(out, ml.ML_COLON))
        if ml.ml_bool(ml.ml_getfield(ml.ml_get(F, 1), 'isTransposed')):
            out = ml.ml_transpose(out)
    return out

def sumColumns(f: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if ml.ml_bool(ml.ml_eq(ml.numel(f), 1)):
        for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(f, 'funs')))):
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(f, 'funs'), ml.sum(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), k), 2), k)
            f = ml.ml_setfield(f, 'funs', _nested_tmp)
        f = ml.ml_setfield(f, 'pointValues', ml.sum(ml.ml_getfield(f, 'pointValues'), 2))
    else:
        s = ml.ml_get(f, 1)
        for k in ml.ml_iter(ml.ml_colon(2, ml.numel(f))):
            s = ml.ml_add(s, ml.ml_get(f, k))
        f = s
    return f

def sumFullDom(f: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    out = 0
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(f, 'funs')))):
        out = ml.ml_add(out, ml.sum(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), k)))
    if ml.ml_bool(ml.isnan(out)):
        out = ml.nan
    return out

def sumSubDom(f: Any = _UNSET, a: Any = _UNSET, b: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    d1 = ml.ml_get(ml.ml_getfield(f, 'domain', False), 1)
    d2 = ml.ml_get(ml.ml_getfield(f, 'domain', False), ml.ml_end(ml.ml_getfield(f, 'domain', False), 0, 1))
    if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isreal(a))) or ml.ml_bool(ml.ml_not(ml.isreal(b))))):
        ml.error('CHEBFUN:CHEBFUN:sum:sumSubDom:complex', 'Chebfun/sum does not support complex limits of integration.')
    if ml.ml_bool((ml.ml_bool(ml.isnumeric(a)) and ml.ml_bool(ml.isnumeric(b)))):
        if ml.ml_bool((ml.ml_bool(ml.ml_lt(ml.min(a, b), d1)) or ml.ml_bool(ml.ml_gt(ml.max(a, b), d2)))):
            ml.error('CHEBFUN:CHEBFUN:sum:sumSubDom:ab', 'Not a valid subdomain.')
        elif ml.ml_bool((ml.ml_bool(ml.ml_eq(a, d1)) and ml.ml_bool(ml.ml_eq(b, d2)))):
            out = ml.sum(f)
            return out
        out = ml.cumsum(f)
        out = ml.ml_sub(ml.feval(out, b), ml.feval(out, a))
        return out
    numCols = ml.ml_dispatch('numColumns', f)
    if ml.ml_bool(ml.ml_gt(numCols, 1)):
        out = chebfun()
        for k in ml.ml_iter(ml.ml_colon(numCols, 1, ml.ml_neg(1))):
            fk = ml.ml_dispatch('extractColumns', f, k)
            out = ml.ml_set_cow(out, sumSubDom(fk, a, b), k)
        return out
    if ml.ml_bool((ml.ml_bool(ml.isa(a, 'chebfun')) and ml.ml_bool(ml.isa(b, 'chebfun')))):
        out = ml.cumsum(f)
        out = ml.ml_sub(ml.compose(b, out), ml.compose(a, out))
    elif ml.ml_bool(ml.isa(b, 'chebfun')):
        if ml.ml_bool(ml.ml_lt(a, d1)):
            ml.error('CHEBFUN:CHEBFUN:sum:sumSubDom:a', 'Not a valid subdomain.')
        out = ml.cumsum(f)
        out = ml.ml_sub(ml.compose(b, out), ml.feval(out, a))
    elif ml.ml_bool(ml.isa(a, 'chebfun')):
        if ml.ml_bool(ml.ml_gt(b, d2)):
            ml.error('CHEBFUN:CHEBFUN:sum:sumSubDom:b', 'Not a valid subdomain.')
        out = ml.cumsum(f)
        out = ml.ml_sub(ml.feval(out, b), ml.compose(a, out))
    return out
