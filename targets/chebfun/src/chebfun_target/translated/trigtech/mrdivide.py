"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/mrdivide.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mrdivide(A: Any = _UNSET, B: Any = _UNSET) -> Any:
    if A is not _UNSET:
        A = ml.ml_copy(A)
    X = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.ml_ne(ml.size(B, 2), ml.size(A, 2))) and ml.ml_bool(ml.ml_not((ml.ml_bool(ml.isa(B, 'double')) and ml.ml_bool(ml.isscalar(B))))))):
        ml.error('CHEBFUN:TRIGTECH:mrdivide:size', 'Matrix dimensions must agree.')
    elif ml.ml_bool(ml.isa(B, 'double')):
        if ml.ml_bool(ml.ml_not(ml.any(ml.ml_get(B, ml.ML_COLON)))):
            X = A.make(ml.ml_nan(1, ml.size(A, 2)))
        elif ml.ml_bool(ml.isscalar(B)):
            X = A
            X = ml.ml_setfield(X, 'values', ml.ml_mrdivide(ml.ml_getfield(A, 'values'), B))
            X = ml.ml_setfield(X, 'coeffs', ml.ml_mrdivide(ml.ml_getfield(A, 'coeffs'), B))
            X = ml.ml_setfield(X, 'isReal', ml.ml_and(ml.ml_getfield(A, 'isReal'), ml.isreal(B)))
        else:
            _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, A, 0)
            Q = _out_0
            R = _out_1
            X = ml.ml_mtimes(Q, ml.ml_mrdivide(R, B))
    elif ml.ml_bool(ml.isa(A, 'double')):
        _out_0, _out_1 = ml.ml_call_nargout(2, ml.qr, B, 0)
        Q = _out_0
        R = _out_1
        X = ml.ml_mtimes(Q, ml.ml_transpose(ml.ml_mrdivide(A, R)))
    elif ml.ml_bool((ml.ml_bool(ml.isa(B, 'trigtech')) and ml.ml_bool(ml.isa(A, 'trigtech')))):
        ml.error('CHEBFUN:TRIGTECH:mrdivide:trigtechDivTrigtech', 'Use ./ to divide by a TRIGTECH.')
    else:
        ml.error('CHEBFUN:TRIGTECH:mrdivide:badArg', '%s/%s is not well-defined.', ml.class_(A), ml.class_(B))
    return X
