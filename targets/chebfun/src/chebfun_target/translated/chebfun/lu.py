"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/lu.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def lu(A: Any = _UNSET, *_varargin: Any) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        varargin = [list(_varargin)] if _varargin else []
        L = ml.ml_empty()
        U = ml.ml_empty()
        p = ml.ml_empty()
        if ml.ml_bool(ml.isempty(A)):
            L = chebfun()
            U = ml.ml_empty()
            p = ml.ml_empty()
            return ml.ml_return_n(_nargout, L, U, p)
        if ml.ml_bool(ml.ml_getfield(ml.ml_get(A, 1), 'isTransposed')):
            ml.error('CHEBFUN:CHEBFUN:lu:sizes', 'CHEBFUN LU works only for column CHEBFUN objects.')
        L = A
        U = ml.zeros(ml.size(L, 2))
        p = ml.ml_nan(ml.size(L, 2), 1)
        for j in ml.ml_iter(ml.ml_colon(1, ml.size(A, 2))):
            Acol = ml.ml_dispatch('extractColumns', A, j)
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.minandmax, Acol)
            vals = _out_0
            pos = _out_1
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.max, ml.abs(vals))
            ignored = _out_0
            idx = _out_1
            pos = ml.ml_get(pos, idx)
            mx = ml.feval(Acol, pos)
            Arow = ml.feval(A, pos)
            if ml.ml_bool(ml.ismember(pos, p)):
                ml.error('CHEBFUN:CHEBFUN:lu:pivot', 'Duplicated pivot location, likely due to ill-conditioning.')
            U = ml.ml_set_cow(U, Arow, j, ml.ML_COLON)
            if ml.ml_bool(ml.ml_eq(j, 1)):
                L = ml.ml_mrdivide(Acol, mx)
            else:
                L = ml.ml_horzcat(L, ml.ml_mrdivide(Acol, mx))
            A = ml.ml_sub(A, ml.ml_mrdivide(ml.ml_mtimes(Acol, Arow), mx))
            p = ml.ml_set_cow(p, pos, j)
        U = ml.triu(U)
        return ml.ml_return_n(_nargout, L, U, p)
