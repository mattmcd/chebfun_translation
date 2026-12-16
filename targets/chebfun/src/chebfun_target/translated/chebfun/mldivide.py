"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/mldivide.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mldivide(A: Any = _UNSET, B: Any = _UNSET) -> Any:
    X = ml.ml_empty()
    if ml.ml_bool(ml.isscalar(A)):
        X = ml.ml_mtimes(ml.ml_mldivide(A, 1), B)
    elif ml.ml_bool(ml.ml_ne(ml.size(A, 1), ml.size(B, 1))):
        ml.error('CHEBFUN:CHEBFUN:mldivide:agree', 'Matrix dimensions must agree.')
    elif ml.ml_bool(ml.isnumeric(A)):
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, ml.ml_ctranspose(B), 0)
        Q = _out_0
        R = _out_1
        X = ml.ml_mtimes(ml.ml_mldivide(A, ml.ml_ctranspose(R)), ml.ml_ctranspose(Q))
    elif ml.ml_bool(ml.ml_getfield(ml.ml_get(A, 1), 'isTransposed')):
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, ml.ml_ctranspose(A), 0)
        Q = _out_0
        R = _out_1
        X = ml.ml_mtimes(Q, ml.ml_mldivide(ml.ml_ctranspose(R), B))
    else:
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, A, 0)
        Q = _out_0
        R = _out_1
        X = ml.ml_mldivide(R, ml.ml_dispatch('innerProduct', Q, B))
    return X
