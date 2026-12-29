"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/max.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def max(f: Any = _UNSET, flag: Any = _UNSET, dim: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (f, flag, dim) if _a is not _UNSET])
        y = ml.ml_empty()
        x = ml.ml_empty()
        if ml.ml_bool(ml.isempty(f)):
            x = ml.ml_empty()
            y = ml.ml_empty()
            return ml.ml_return_n(_nargout, y, x)
        if ml.ml_bool(ml.ml_eq(_nargin, 3)):
            if ml.ml_bool(ml.ml_not(ml.any(ml.ml_eq(dim, ml.ml_horzcat(1, 2))))):
                ml.error('CHEBFUN:CHEBFUN:max:badDim', 'DIM input to CHEBFUN MAX must be 1 or 2.')
            if ml.ml_bool(ml.ml_ne(dim, ml.ml_add(1, ml.ml_getfield(ml.ml_get(f, 1), 'isTransposed')))):
                f = ml.ml_dispatch('cheb2cell', f)
                y = ml.ml_neg(ml.realmax)
                for k in ml.ml_iter(ml.ml_colon(1, ml.numel(f))):
                    y = maxOfTwoChebfuns(y, ml.ml_cell_get(f, k))
                y = ml.ml_dispatch('merge', y)
                return ml.ml_return_n(_nargout, y, x)
        if ml.ml_bool((ml.ml_bool(ml.ml_gt(_nargin, 2)) and ml.ml_bool(ml.isempty(flag)))):
            flag = 'global'
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 1)) or ml.ml_bool(ml.strcmp(flag, 'global')))):
            _out_0, _out_1 = ml.ml_call_nargout(2, globalMax, f)
            y = _out_0
            x = _out_1
        elif ml.ml_bool((ml.ml_bool(ml.isa(flag, 'chebfun')) or ml.ml_bool(ml.isnumeric(flag)))):
            y = maxOfTwoChebfuns(f, flag)
        elif ml.ml_bool(ml.strcmp(flag, 'local')):
            _out_0, _out_1 = ml.ml_call_nargout(2, localMax, f)
            y = _out_0
            x = _out_1
        else:
            ml.error('CHEBFUN:CHEBFUN:max:flag', 'Unrecognized flag.')
        return ml.ml_return_n(_nargout, y, x)

def globalMax(f: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        y = ml.ml_empty()
        x = ml.ml_empty()
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.minandmax, f)
        y = _out_0
        x = _out_1
        y = ml.ml_get(y, 2, ml.ML_COLON)
        x = ml.ml_get(x, 2, ml.ML_COLON)
        return ml.ml_return_n(_nargout, y, x)

def localMax(f: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        y = ml.ml_empty()
        x = ml.ml_empty()
        endptMaxLoc = ml.ml_empty()
        maximaLoc = ml.ml_empty()
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.minandmax, f, 'local')
        y = _out_0
        x = _out_1
        ends = ml.ml_transpose(ml.ml_get(ml.ml_getfield(ml.ml_get(f, 1), 'domain', False), ml.ml_horzcat(1, ml.ml_end(ml.ml_getfield(ml.ml_get(f, 1), 'domain', False), 0, 1))))
        f = ml.mat2cell(f)
        for k in ml.ml_iter(ml.ml_colon(1, ml.numel(f))):
            dfk = ml.diff(ml.ml_cell_get(f, k))
            dfk2 = ml.diff(dfk)
            maximaLoc = ml.ml_lt(ml.feval(ml.diff(ml.ml_cell_get(f, k), 2), ml.ml_get(x, ml.ML_COLON, k)), 0)
            dfk_ends = ml.feval(dfk, ends)
            endptMaxLoc = ml.ml_lt(ml.ml_times(dfk_ends, ml.ml_ctranspose(ml.ml_horzcat(1, ml.ml_neg(1)))), 0)
            smallEndDer = ml.ml_lt(ml.abs(dfk_ends), ml.ml_mtimes(ml.ml_mtimes(1e3, ml.ml_dispatch('vscale', dfk)), ml.eps))
            endptMaxLoc = ml.ml_set_cow(endptMaxLoc, ml.ml_lt(ml.feval(dfk2, ml.ml_get(ends, smallEndDer)), 0), smallEndDer)
            maximaLoc = ml.ml_set_cow(maximaLoc, ml.ml_get(endptMaxLoc, 1), 1)
            maximaLoc = ml.ml_set_cow(maximaLoc, ml.ml_get(endptMaxLoc, 2), ml.ml_eq(ml.ml_get(x, ml.ML_COLON, k), ml.ml_get(ends, 2)))
            y = ml.ml_set_cow(y, ml.NaN, ml.ml_not(maximaLoc), k)
            x = ml.ml_set_cow(x, ml.NaN, ml.ml_not(maximaLoc), k)
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.sort, ml.ml_get(x, ml.ML_COLON, k))
            x = ml.ml_set_cow(x, _out_0, ml.ML_COLON, k)
            maximaLoc = _out_1
            y = ml.ml_set_cow(y, ml.ml_get(y, maximaLoc, k), ml.ML_COLON, k)
        x = ml.ml_set_cow(x, ml.ml_empty(), ml.all(ml.isnan(x), 2), ml.ML_COLON)
        y = ml.ml_set_cow(y, ml.ml_empty(), ml.all(ml.isnan(y), 2), ml.ML_COLON)
        return ml.ml_return_n(_nargout, y, x)

def maxOfTwoChebfuns(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, g) if _a is not _UNSET])
    h = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isreal(f)) and ml.ml_bool(ml.isreal(g)))) and ml.ml_bool(ml.ml_lt(_nargin, 3)))):
        S = ml.sign(ml.ml_sub(f, g))
    else:
        S = ml.sign(ml.ml_sub(ml.abs(f), ml.abs(g)))
    H = ml.ml_mtimes(0.5, ml.ml_add(S, 1))
    notH = ml.ml_mtimes(0.5, ml.ml_sub(1, S))
    h = ml.ml_add(ml.ml_times(H, f), ml.ml_times(notH, g))
    h = ml.ml_dispatch('simplify', h)
    return h
