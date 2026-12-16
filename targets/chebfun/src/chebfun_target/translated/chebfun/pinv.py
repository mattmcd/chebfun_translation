"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/pinv.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def pinv(A: Any = _UNSET, tol: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (A, tol) if _a is not _UNSET])
    X = ml.ml_empty()
    if ml.ml_bool(ml.ml_getfield(ml.ml_get(A, 1), 'isTransposed')):
        ml.error('CHEBFUN:CHEBFUN:pinv:row', 'PINV only defined for column CHEBFUN objects.')
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.svd, A, 0)
    U = _out_0
    S = _out_1
    V = _out_2
    s = ml.diag(S)
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        tol = ml.max(ml.ml_mtimes(ml.length(A), ml.ml_eps(ml.max(s))), ml.ml_mtimes(ml.ml_dispatch('vscale', A), ml.eps))
    r = ml.sum(ml.ml_gt(s, tol))
    if ml.ml_bool(ml.ml_eq(r, 0)):
        X = ml.ml_mtimes(0, ml.ml_ctranspose(A))
    else:
        U = ml.ml_dispatch('extractColumns', U, ml.ml_colon(1, r))
        S = ml.diag(ml.ml_rdivide(ml.ones(r, 1), ml.ml_get(s, ml.ml_colon(1, r))))
        V = ml.ml_get(V, ml.ML_COLON, ml.ml_colon(1, r))
        X = ml.ml_mtimes(ml.ml_mtimes(V, S), ml.ml_ctranspose(U))
    return X
