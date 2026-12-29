"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/minandmax.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def minandmax(f: Any = _UNSET, flag: Any = _UNSET, dim: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (f, flag, dim) if _a is not _UNSET])
        y = ml.ml_empty()
        x = ml.ml_empty()
        xx = ml.ml_empty()
        yy = ml.ml_empty()
        if ml.ml_bool(ml.isempty(f)):
            x = ml.ml_empty()
            y = ml.ml_empty()
            return ml.ml_return_n(_nargout, y, x)
        if ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 3)) and ml.ml_bool(ml.ml_ne(dim, ml.ml_add(1, ml.ml_getfield(ml.ml_get(f, 1), 'isTransposed')))))):
            y = chebfun()
            y = ml.ml_set_cow(y, ml.min(f, ml.ml_empty(), dim), 1)
            y = ml.ml_set_cow(y, ml.max(f, ml.ml_empty(), dim), 2)
            return ml.ml_return_n(_nargout, y, x)
        numCols = ml.ml_dispatch('numColumns', f)
        if ml.ml_bool((ml.ml_bool(ml.ml_gt(_nargin, 1)) and ml.ml_bool(ml.strcmpi(flag, 'local')))):
            _out_0, _out_1 = ml.ml_call_nargout(2, localMinAndMax, f)
            y = _out_0
            x = _out_1
            return ml.ml_return_n(_nargout, y, x)
        if ml.ml_bool(ml.ml_gt(numCols, 1)):
            f = ml.mat2cell(f)
            x = ml.zeros(2, numCols)
            y = ml.zeros(2, numCols)
            for k in ml.ml_iter(ml.ml_colon(1, ml.numel(f))):
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.minandmax, ml.ml_cell_get(f, k))
                y = ml.ml_set_cow(y, _out_0, ml.ML_COLON, k)
                x = ml.ml_set_cow(x, _out_1, ml.ML_COLON, k)
            return ml.ml_return_n(_nargout, y, x)
        if ml.ml_bool(ml.ml_not(ml.isreal(f))):
            realf = ml.real(f)
            imagf = ml.imag(f)
            g = ml.ml_add(ml.ml_times(realf, realf), ml.ml_times(imagf, imagf))
            g = ml.ml_dispatch('simplify', g)
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.minandmax, g)
            z = _out_0
            x = _out_1
            z = ml.sqrt(z)
            y = ml.feval(f, x)
            tol = ml.ml_mtimes(100, ml.ml_eps(z))
            idx = ml.ml_lt(ml.abs(ml.ml_sub(ml.abs(y), z)), tol)
            if ml.ml_bool(ml.ml_not(ml.all(ml.ml_get(idx, ml.ML_COLON)))):
                yl = ml.feval(f, x, 'left')
                idxl = ml.ml_and(ml.ml_not(idx), ml.ml_lt(ml.abs(ml.ml_sub(ml.abs(yl), z)), tol))
                y = ml.ml_set_cow(y, ml.ml_get(yl, idxl), idxl)
                x = ml.ml_set_cow(x, ml.ml_sub(ml.ml_get(x, idxl), ml.ml_eps(ml.ml_get(x, idxl))), idxl)
                idx = ml.ml_or(idx, idxl)
                if ml.ml_bool(ml.ml_not(ml.all(ml.ml_get(idx, ml.ML_COLON)))):
                    yr = ml.feval(f, x, 'right')
                    idxr = ml.ml_and(ml.ml_not(idx), ml.ml_lt(ml.abs(ml.ml_sub(ml.abs(yr), z)), tol))
                    y = ml.ml_set_cow(y, ml.ml_get(yr, idxr), idxr)
                    x = ml.ml_set_cow(x, ml.ml_add(ml.ml_get(x, idxr), ml.ml_eps(ml.ml_get(x, idxr))), idxr)
                    idx = ml.ml_or(idx, idxr)
                    if ml.ml_bool(ml.ml_not(ml.all(idx))):
                        ml.warning('CHEBFUN:CHEBFUN:minandmax:complexFail', 'Something has gone wrong in locating complex-valued min/max.')
            return ml.ml_return_n(_nargout, y, x)
        dom = ml.ml_getfield(f, 'domain')
        nfuns = ml.numel(ml.ml_getfield(f, 'funs'))
        yy = ml.zeros(nfuns, 2)
        xx = ml.zeros(nfuns, 2)
        for k in ml.ml_iter(ml.ml_colon(1, nfuns)):
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.minandmax, ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), k))
            yy = ml.ml_set_cow(yy, _out_0, k, ml.ML_COLON)
            xx = ml.ml_set_cow(xx, _out_1, k, ml.ML_COLON)
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.min, ml.ml_get(yy, ml.ML_COLON, 1))
        y = ml.ml_set_cow(y, _out_0, 1)
        I1 = _out_1
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.ml_get(yy, ml.ML_COLON, 2))
        y = ml.ml_set_cow(y, _out_0, 2)
        I2 = _out_1
        x = ml.ml_set_cow(x, ml.ml_get(xx, I1, 1), 1)
        x = ml.ml_set_cow(x, ml.ml_get(xx, I2, 2), 2)
        ind = ml.find(ml.ml_lt(ml.ml_get(ml.ml_getfield(f, 'pointValues', False), ml.ML_COLON, 1), ml.ml_get(y, 1)))
        if ml.ml_bool(ml.ml_not(ml.isempty(ind))):
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.min, ml.ml_get(ml.ml_getfield(f, 'pointValues', False), ind, 1))
            y = ml.ml_set_cow(y, _out_0, 1)
            k = _out_1
            x = ml.ml_set_cow(x, ml.ml_get(dom, ml.ml_get(ind, k)), 1)
        ind = ml.find(ml.ml_gt(ml.ml_get(ml.ml_getfield(f, 'pointValues', False), ml.ML_COLON, 1), ml.ml_get(y, 2)))
        if ml.ml_bool(ml.ml_not(ml.isempty(ind))):
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.ml_get(ml.ml_getfield(f, 'pointValues', False), ind, 1))
            y = ml.ml_set_cow(y, _out_0, 2)
            k = _out_1
            x = ml.ml_set_cow(x, ml.ml_get(dom, ml.ml_get(ind, k)), 2)
        y = ml.ml_transpose(y)
        x = ml.ml_transpose(x)
        return ml.ml_return_n(_nargout, y, x)

def localMinAndMax(f: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        y = ml.ml_empty()
        x = ml.ml_empty()
        df = ml.ml_empty()
        df = ml.diff(f)
        for k in ml.ml_iter(ml.ml_colon(1, ml.numel(df))):
            _nested_tmp = ml.ml_set_cow(ml.ml_getfield_or_empty(ml.ml_get(df, k), 'pointValues'), 0, ml.ml_horzcat(1, ml.ml_end(ml.ml_getfield_or_empty(ml.ml_get(df, k), 'pointValues'), 0, 2)), ml.ML_COLON)
            _nested_tmp = ml.ml_setfield(ml.ml_get(df, k), 'pointValues', _nested_tmp)
            df = ml.ml_set_cow(df, _nested_tmp, k)
        x = ml.roots(df)
        y = ml.zeros(ml.size(x))
        for k in ml.ml_iter(ml.ml_colon(1, ml.size(x, 2))):
            tmp = ml.feval(f, ml.ml_get(x, ml.ML_COLON, k))
            y = ml.ml_set_cow(y, ml.ml_get(tmp, ml.ML_COLON, k), ml.ML_COLON, k)
        y = ml.ml_set_cow(y, ml.NaN, ml.isnan(x))
        return ml.ml_return_n(_nargout, y, x)
