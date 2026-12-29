"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ballfun/projectOntoBMCIII.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
ballfun = LazySymbol('chebfun_nd.translated.ballfun._class', 'ballfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def projectOntoBMCIII(f: Any = _UNSET) -> Any:
    F = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        return f
    F = ml.ml_getfield(f, 'coeffs')
    F = ml.permute(F, ml.ml_horzcat(1, 3, 2))
    for l in ml.ml_iter(ml.ml_colon(1, ml.size(F, 3))):
        F = ml.ml_set_cow(F, projectOntoRTheta(ml.ml_get(F, ml.ML_COLON, ml.ML_COLON, l)), ml.ML_COLON, ml.ML_COLON, l)
    F = ml.permute(F, ml.ml_horzcat(1, 3, 2))
    f = ballfun(F, 'coeffs')
    return f

def projectOntoRTheta(X: Any = _UNSET) -> Any:
    if X is not _UNSET:
        X = ml.ml_copy(X)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, X)
    m = _out_0
    n = _out_1
    zeroMode = ml.ml_add(ml.floor(ml.ml_mrdivide(n, 2)), 1)
    evenModes = ml.ml_horzcat(ml.fliplr(ml.ml_colon(ml.ml_sub(zeroMode, 2), 1, ml.ml_neg(2))), ml.ml_colon(ml.ml_add(zeroMode, 2), n, 2))
    oddModes = ml.ml_horzcat(ml.fliplr(ml.ml_colon(ml.ml_sub(zeroMode, 1), 1, ml.ml_neg(2))), ml.ml_colon(ml.ml_add(zeroMode, 1), n, 2))
    I = ml.eye(m)
    A = ml.ml_get(I, ml.ml_colon(2, ml.ml_end(I, 0, 2), 2), ml.ML_COLON)
    C = ml.ml_mldivide(A, ml.ml_mtimes(A, ml.ml_get(X, ml.ML_COLON, zeroMode)))
    C = ml.ml_mldivide(I, C)
    X = ml.ml_set_cow(X, ml.ml_sub(ml.ml_get(X, ml.ML_COLON, zeroMode), C), ml.ML_COLON, zeroMode)
    A = ml.real(ml.ml_power(ml.ml_neg(1j), ml.ml_colon(0, ml.ml_sub(m, 1))))
    C = ml.ml_mldivide(A, ml.ml_mtimes(A, ml.ml_get(X, ml.ML_COLON, evenModes)))
    C = ml.ml_mldivide(I, C)
    X = ml.ml_set_cow(X, ml.ml_sub(ml.ml_get(X, ml.ML_COLON, evenModes), C), ml.ML_COLON, evenModes)
    A = ml.ml_get(I, ml.ml_colon(1, ml.ml_end(I, 0, 2), 2), ml.ML_COLON)
    C = ml.ml_mldivide(A, ml.ml_mtimes(A, ml.ml_get(X, ml.ML_COLON, oddModes)))
    C = ml.ml_mldivide(I, C)
    X = ml.ml_set_cow(X, ml.ml_sub(ml.ml_get(X, ml.ML_COLON, oddModes), C), ml.ML_COLON, oddModes)
    return X
