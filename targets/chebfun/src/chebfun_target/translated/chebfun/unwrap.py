"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/unwrap.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def unwrap(p: Any = _UNSET, jumpTol: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (p, jumpTol) if _a is not _UNSET])
    if p is not _UNSET:
        p = ml.ml_copy(p)
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        jumpTol = ml.pi
    for k in ml.ml_iter(ml.ml_colon(1, ml.numel(p))):
        p = ml.ml_set_cow(p, columnUnwrap(ml.ml_get(p, k), jumpTol), k)
    return p

def columnUnwrap(p: Any = _UNSET, jumpTol: Any = _UNSET) -> Any:
    if p is not _UNSET:
        p = ml.ml_copy(p)
    def mymod(f: Any = _UNSET, g: Any = _UNSET) -> Any:
        m = ml.ml_empty()
        m = ml.min(ml.ml_vertcat(ml.abs(ml.mod(f, g)), ml.abs(ml.mod(f, ml.ml_neg(g))), ml.abs(ml.mod(ml.ml_neg(f), g)), ml.abs(ml.mod(ml.ml_neg(f), ml.ml_neg(g)))))
        return m

    if ml.ml_bool((ml.ml_bool(ml.isempty(p)) or ml.ml_bool(ml.ml_eq(ml.numel(ml.ml_getfield(p, 'funs')), 1)))):
        return p
    if ml.ml_bool(ml.ml_gt(ml.size(ml.ml_cell_get(ml.ml_getfield(p, 'funs', False), 1), 2), 1)):
        ml.error('CHEBFUN:CHEBFUN:unwrap:array', 'UNWRAP() does not support array-valued CHEBFUN objects.')
    vs = ml.ml_dispatch('vscale', p)
    tol = ml.ml_mtimes(ml.ml_mtimes(100, ml.eps), vs)
    lvals = ml.ml_transpose(ml.feval(p, ml.ml_getfield(p, 'domain'), 'left'))
    rvals = ml.ml_transpose(ml.feval(p, ml.ml_getfield(p, 'domain'), 'right'))
    idxl = ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_getfield(p, 'pointValues'), lvals)), ml.ml_mtimes(100, tol))
    idxr = ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_getfield(p, 'pointValues'), rvals)), ml.ml_mtimes(100, tol))
    idx1 = ml.ml_lt(mymod(ml.abs(ml.ml_sub(lvals, rvals)), ml.ml_mtimes(2, jumpTol)), tol)
    idx2 = ml.ml_gt(ml.abs(ml.ml_sub(lvals, rvals)), tol)
    idx = ml.ml_and(idx1, idx2)
    scale = ml.round(ml.ml_mrdivide(ml.ml_sub(lvals, rvals), ml.ml_mtimes(2, jumpTol)))
    shift = ml.cumsum(ml.ml_mtimes(ml.ml_mtimes(ml.ml_times(idx, scale), 2), jumpTol))
    for j in ml.ml_iter(ml.ml_colon(2, ml.numel(ml.ml_getfield(p, 'funs')))):
        _nested_tmp = ml.ml_cell_set(ml.ml_getfield_or_empty(p, 'funs'), ml.ml_add(ml.ml_cell_get(ml.ml_getfield(p, 'funs', False), j), ml.ml_get(shift, j)), j)
        p = ml.ml_setfield(p, 'funs', _nested_tmp)
    _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(p, 'pointValues'), ml.feval(p, ml.ml_get(ml.ml_getfield(p, 'domain', False), idxl), 'left'), idxl, ml.ML_COLON)
    p = ml.ml_setfield(p, 'pointValues', _nested_tmp)
    _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(p, 'pointValues'), ml.feval(p, ml.ml_get(ml.ml_getfield(p, 'domain', False), idxr), 'right'), idxr, ml.ML_COLON)
    p = ml.ml_setfield(p, 'pointValues', _nested_tmp)
    p = ml.ml_dispatch('merge', p, ml.ml_transpose(ml.find(idx)))
    return p
