"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/cumsum.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def cumsum(f: Any = _UNSET, m: Any = _UNSET, dim: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, m, dim) if _a is not _UNSET])
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if ml.ml_bool(ml.isempty(f)):
        return f
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        m = 1
    if ml.ml_bool(ml.ml_lt(_nargin, 3)):
        dim = ml.ml_add(1, ml.ml_getfield(ml.ml_get(f, 1), 'isTransposed'))
    if ml.ml_bool(ml.ml_ne(ml.round(m), m)):
        f = ml.ml_dispatch('fracInt', f, m)
        return f
    if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(dim, 1)) and ml.ml_bool(ml.ml_not(ml.ml_getfield(ml.ml_get(f, 1), 'isTransposed'))))) or ml.ml_bool((ml.ml_bool(ml.ml_eq(dim, 2)) and ml.ml_bool(ml.ml_getfield(ml.ml_get(f, 1), 'isTransposed')))))):
        for k in ml.ml_iter(ml.ml_colon(1, ml.numel(f))):
            if ml.ml_bool(ml.ml_dispatch('isdelta', ml.ml_get(f, k))):
                f = ml.ml_set_cow(f, pruneDeltas(ml.ml_get(f, k)), k)
            f = ml.ml_set_cow(f, cumsumContinousDim(ml.ml_get(f, k), m), k)
    else:
        f = cumsumFiniteDim(f, m)
    return f

def cumsumContinousDim(f: Any = _UNSET, m: Any = _UNSET) -> Any:
    newFuns = ml.ml_empty()
    numFuns = ml.numel(ml.ml_getfield(f, 'funs'))
    transState = ml.ml_getfield(ml.ml_get(f, 1), 'isTransposed')
    if ml.ml_bool(ml.ml_dispatch('isPeriodicTech', f)):
        c = ml.ml_dispatch('trigcoeffs', f)
        numCoeffs = ml.size(c, 1)
        if ml.ml_bool(ml.ml_eq(ml.mod(numCoeffs, 2), 0)):
            ind = ml.ml_add(ml.ml_mrdivide(numCoeffs, 2), 1)
        else:
            ind = ml.ml_mrdivide(ml.ml_add(numCoeffs, 1), 2)
        if ml.ml_bool(ml.any(ml.ml_gt(ml.abs(ml.ml_get(c, ind, ml.ML_COLON)), ml.ml_mtimes(ml.ml_mtimes(1e1, ml.ml_dispatch('vscale', f)), ml.eps)))):
            f = chebfun(f)
    for l in ml.ml_iter(ml.ml_colon(1, m)):
        funs = ml.ml_cell()
        rVal = 0
        for j in ml.ml_iter(ml.ml_colon(1, numFuns)):
            newFuns = ml.cumsum(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), j))
            if ml.ml_bool(ml.ml_not(ml.iscell(newFuns))):
                newFuns = ml.ml_cell((newFuns,))
            for k in ml.ml_iter(ml.ml_colon(1, ml.numel(newFuns))):
                newFuns = ml.ml_cell_set(newFuns, ml.ml_add(ml.ml_cell_get(newFuns, k), rVal), k)
            funs = ml.ml_horzcat(funs, newFuns)
            rVal = ml.get(ml.ml_cell_get(funs, ml.ml_end(funs, 0, 1)), 'rval')
        f = chebfun(funs)
    if ml.ml_bool(transState):
        f = ml.ml_transpose(f)
    return f

def cumsumFiniteDim(f: Any = _UNSET, m: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if ml.ml_bool(ml.ml_eq(ml.numel(f), 1)):
        for k in ml.ml_iter(ml.ml_colon(1, ml.numel(ml.ml_getfield(f, 'funs')))):
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(f, 'funs'), ml.cumsum(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), k), m, 2), k)
            f = ml.ml_setfield(f, 'funs', _nested_tmp)
    else:
        numCols = ml.numel(f)
        for j in ml.ml_iter(ml.ml_colon(1, m)):
            for k in ml.ml_iter(ml.ml_colon(2, ml.ml_sub(numCols, j))):
                f = ml.ml_set_cow(f, ml.ml_add(ml.ml_get(f, k), ml.ml_get(f, ml.ml_sub(k, 1))), k)
    return f

def pruneDeltas(f: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    nFuns = ml.numel(ml.ml_getfield(f, 'funs'))
    for k in ml.ml_iter(ml.ml_colon(1, ml.ml_sub(nFuns, 1))):
        if ml.ml_bool(ml.ml_dispatch('isdelta', ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), k))):
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'transferDeltas', ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), k), ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), ml.ml_add(k, 1)))
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(f, 'funs'), _out_0, k)
            f = ml.ml_setfield(f, 'funs', _nested_tmp)
            _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(f, 'funs'), _out_1, ml.ml_add(k, 1))
            f = ml.ml_setfield(f, 'funs', _nested_tmp)
    return f
