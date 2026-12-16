"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/mrdivide.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mrdivide(B: Any = _UNSET, A: Any = _UNSET, flag: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (B, A, flag) if _a is not _UNSET])
    X = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 3)):
        flag = 0
    else:
        flag = ml.any(ml.strcmpi(flag, ml.ml_cell(('least-squares', 'ls'))))
    if ml.ml_bool(ml.ml_not(flag)):
        X = ml.ml_rdivide(B, A)
    else:
        X = mrdivide_ls(B, A)
    return X

def mrdivide_ls(B: Any = _UNSET, A: Any = _UNSET) -> Any:
    X = ml.ml_empty()
    if ml.ml_bool(ml.isscalar(A)):
        if ml.ml_bool(ml.ml_eq(A, 0)):
            ml.error('CHEBFUN:CHEBFUN:mrdivide:divisionByZero', 'Division by zero.')
        X = ml.ml_mtimes(B, ml.ml_mrdivide(1, A))
    elif ml.ml_bool(ml.ml_ne(ml.size(A, 2), ml.size(B, 2))):
        ml.error('CHEBFUN:CHEBFUN:mrdivide:dimensions', 'Matrix dimensions must agree.')
    elif ml.ml_bool(ml.isnumeric(A)):
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, B, 0)
        Q = _out_0
        R = _out_1
        X = ml.ml_mtimes(Q, ml.ml_mrdivide(R, A))
    elif ml.ml_bool(ml.ml_not(ml.ml_getfield(ml.ml_get(A, 1), 'isTransposed'))):
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, A, 0)
        Q = _out_0
        R = _out_1
        X = ml.ml_mtimes(mrdivide_ls(B, R), ml.ml_ctranspose(Q))
    else:
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, ml.ml_ctranspose(A), 0)
        Q = _out_0
        R = _out_1
        X = mrdivide_ls(ml.ml_mtimes(B, Q), ml.ml_ctranspose(R))
    return X
