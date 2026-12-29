"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/feval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def feval(f: Any = _UNSET, x: Any = _UNSET, y: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        out = ml.ml_empty()
        return out
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'cdr', f)
    cols = _out_0
    D = _out_1
    rows = _out_2
    if ml.ml_bool((ml.ml_bool(ml.strcmpi(x, ':')) and ml.ml_bool(ml.strcmpi(y, ':')))):
        out = f
    elif ml.ml_bool((ml.ml_bool(ml.strcmpi(x, ':')) and ml.ml_bool(ml.isnumeric(y)))):
        y = ml.ml_get(y, ml.ML_COLON)
        out = ml.ml_mtimes(ml.ml_mtimes(ml.feval(cols, y), D), ml.ml_transpose(rows))
        out = ml.ml_dispatch('simplify', out, ml.ml_empty(), 'globaltol')
    elif ml.ml_bool((ml.ml_bool(ml.isnumeric(x)) and ml.ml_bool(ml.strcmpi(y, ':')))):
        x = ml.ml_get(x, ml.ML_COLON)
        out = ml.ml_mtimes(ml.ml_mtimes(cols, D), ml.ml_transpose(ml.feval(rows, x)))
        out = ml.ml_dispatch('simplify', out, ml.ml_empty(), 'globaltol')
    elif ml.ml_bool((ml.ml_bool(ml.isnumeric(x)) and ml.ml_bool(ml.isnumeric(y)))):
        if ml.ml_bool((ml.ml_bool(ml.ml_ge(ml.ndims(x), 3)) and ml.ml_bool(ml.isequal(ml.size(x), ml.size(y))))):
            sizeX = ml.size(x)
            x = ml.ml_get(x, ml.ML_COLON)
            y = ml.ml_get(y, ml.ML_COLON)
            out = ml.feval(f, x, y)
            out = ml.reshape(out, sizeX)
            return out
        takeTranspose = 0
        if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_gt(ml.min(ml.size(x)), 1)) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(x), ml.size(y)))))) and ml.ml_bool(ml.ml_eq(ml.numel(ml.size(x)), 2)))):
            if ml.ml_bool((ml.ml_bool(ml.ml_le(ml.max(ml.max(ml.abs(ml.bsxfun(ml.ml_sub, x, ml.ml_get(x, 1, ml.ML_COLON))))), ml.ml_mtimes(10, ml.eps))) and ml.ml_bool(ml.ml_le(ml.max(ml.max(ml.abs(ml.bsxfun(ml.ml_sub, y, ml.ml_get(y, ml.ML_COLON, 1))))), ml.ml_mtimes(10, ml.eps))))):
                x = ml.ml_get(x, 1, ml.ML_COLON)
                y = ml.ml_get(y, ml.ML_COLON, 1)
            elif ml.ml_bool((ml.ml_bool(ml.ml_le(ml.max(ml.max(ml.abs(ml.bsxfun(ml.ml_sub, y, ml.ml_get(y, 1, ml.ML_COLON))))), ml.ml_mtimes(10, ml.eps))) and ml.ml_bool(ml.ml_le(ml.max(ml.max(ml.abs(ml.bsxfun(ml.ml_sub, x, ml.ml_get(x, ml.ML_COLON, 1))))), ml.ml_mtimes(10, ml.eps))))):
                x = ml.ml_get(x, ml.ML_COLON, 1)
                y = ml.ml_get(y, 1, ml.ML_COLON)
                takeTranspose = 1
            else:
                _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, x)
                m = _out_0
                n = _out_1
                out = ml.zeros(m, n)
                if ml.ml_bool(ml.ml_gt(m, n)):
                    for ii in ml.ml_iter(ml.ml_colon(1, n)):
                        out = ml.ml_set_cow(out, ml.dot(ml.ml_mtimes(ml.feval(cols, ml.ml_get(y, ml.ML_COLON, ii)), D), ml.feval(rows, ml.ml_get(x, ml.ML_COLON, ii)), 2), ml.ML_COLON, ii)
                else:
                    for jj in ml.ml_iter(ml.ml_colon(1, m)):
                        out = ml.ml_set_cow(out, ml.dot(ml.ml_mtimes(ml.feval(cols, ml.ml_transpose(ml.ml_get(y, jj, ml.ML_COLON))), D), ml.feval(rows, ml.ml_transpose(ml.ml_get(x, jj, ml.ML_COLON))), 2), jj, ml.ML_COLON)
                return out
        if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.isvector(x)) and ml.ml_bool(ml.ml_not(ml.isscalar(x))))) and ml.ml_bool(ml.all(ml.ml_eq(ml.size(x), ml.size(y)))))):
            out = ml.ml_mtimes(ml.ml_times(ml.feval(cols, ml.ml_get(y, ml.ML_COLON)), ml.feval(rows, ml.ml_get(x, ml.ML_COLON))), ml.diag(D))
            if ml.ml_bool(ml.ml_eq(ml.size(x, 1), 1)):
                takeTranspose = 1
        else:
            out = ml.ml_mtimes(ml.ml_mtimes(ml.feval(cols, ml.ml_get(y, ml.ML_COLON)), D), ml.ml_transpose(ml.feval(rows, ml.ml_get(x, ml.ML_COLON))))
        if ml.ml_bool(takeTranspose):
            out = ml.ml_transpose(out)
    else:
        ml.error('CHEBFUN:SEPARABLEAPPROX:feval:inputs', 'Unrecognized arguments for evaluation.')
    return out
