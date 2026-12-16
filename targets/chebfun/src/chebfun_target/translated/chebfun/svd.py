"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/svd.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def svd(A: Any = _UNSET, econ: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (A, econ) if _a is not _UNSET])
        U = ml.ml_empty()
        S = ml.ml_empty()
        V = ml.ml_empty()
        if ml.ml_bool((ml.ml_bool(ml.ml_gt(_nargin, 2)) or ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 2)) and ml.ml_bool(ml.ml_ne(econ, 0)))))):
            ml.error('CHEBFUN:CHEBFUN:svd:twoArgs', 'Use svd(A) or svd(A, 0) for SVD of array-valued CHEBFUN.')
        if ml.ml_bool(ml.ml_getfield(ml.ml_get(A, 1), 'isTransposed')):
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, ml.ml_ctranspose(A))
            Q = _out_0
            R = _out_1
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.svd, R, 0)
            V = _out_0
            S = _out_1
            U = _out_2
            V = ml.ml_mtimes(Q, V)
        else:
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, A)
            Q = _out_0
            R = _out_1
            _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.svd, R, 0)
            U = _out_0
            S = _out_1
            V = _out_2
            U = ml.ml_mtimes(Q, U)
        if ml.ml_bool(ml.ml_lt(_nargout, 2)):
            U = ml.diag(S)
        return ml.ml_return_n(_nargout, U, S, V)
