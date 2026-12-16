"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/subspace.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def subspace(A: Any = _UNSET, B: Any = _UNSET) -> Any:
    theta = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isa(A, 'chebfun'))) or ml.ml_bool(ml.ml_not(ml.isa(B, 'chebfun'))))):
        ml.error('CHEBFUN:CHEBFUN:subspace:argin', 'Both A and B must be column CHEBFUN.')
    if ml.ml_bool(ml.ml_not(ml.ml_dispatch('domainCheck', A, B))):
        ml.error('CHEBFUN:CHEBFUN:subspace:domain', 'Domain mismatch.')
    if ml.ml_bool(ml.ml_getfield(ml.ml_get(A, 1), 'isTransposed')):
        if ml.ml_bool(ml.ml_not(ml.ml_getfield(ml.ml_get(B, 1), 'isTransposed'))):
            ml.error('CHEBFUN:CHEBFUN:subspace:trans', 'Dimension mismatch (transpose).')
        A = ml.ml_transpose(A)
        B = ml.ml_transpose(B)
    A = ml.orth(A)
    B = ml.orth(B)
    C = ml.ml_dispatch('innerProduct', A, B)
    S = ml.svd(C)
    cosTheta = ml.min(S)
    if ml.ml_bool(ml.ml_lt(cosTheta, 0.8)):
        theta = ml.acos(cosTheta)
    else:
        if ml.ml_bool(ml.ml_lt(ml.size(A, 2), ml.size(B, 2))):
            sinTheta = ml.norm(ml.ml_sub(A, ml.ml_mtimes(B, ml.ml_ctranspose(C))))
        else:
            sinTheta = ml.norm(ml.ml_sub(B, ml.ml_mtimes(A, C)))
        theta = ml.asin(sinTheta)
    return theta
