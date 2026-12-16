"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@bndfun/mrdivide.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mrdivide(A: Any = _UNSET, B: Any = _UNSET) -> Any:
    if A is not _UNSET:
        A = ml.ml_copy(A)
    if B is not _UNSET:
        B = ml.ml_copy(B)
    X = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.ml_ne(ml.size(B, 2), ml.size(A, 2))) and ml.ml_bool(ml.ml_not((ml.ml_bool(ml.isa(B, 'double')) and ml.ml_bool(ml.isscalar(B))))))):
        ml.error('CHEBFUN:BNDFUN:mrdivide:size', 'Matrix dimensions must agree.')
    elif ml.ml_bool(ml.isa(B, 'double')):
        if ml.ml_bool(ml.isscalar(B)):
            X = A
            X = ml.ml_setfield(X, 'onefun', ml.ml_mrdivide(ml.ml_getfield(X, 'onefun'), B))
        else:
            X = A
            X = ml.ml_setfield(X, 'onefun', ml.ml_mrdivide(ml.ml_getfield(A, 'onefun'), B))
    elif ml.ml_bool(ml.isa(A, 'double')):
        X = B
        X = ml.ml_setfield(X, 'onefun', ml.ml_mrdivide(A, ml.ml_getfield(B, 'onefun')))
        X = ml.ml_mrdivide(X, ml.ml_mtimes(0.5, ml.diff(ml.ml_getfield(B, 'domain'))))
    elif ml.ml_bool((ml.ml_bool(ml.isa(B, 'bndfun')) and ml.ml_bool(ml.isa(A, 'bndfun')))):
        ml.error('CHEBFUN:BNDFUN:mrdivide:bndfunDivBndfun', 'Use ./ to divide BNDFUN by a BNDFUN.')
    else:
        ml.error('CHEBFUN:BNDFUN:mrdivide:badArg', '%s/%s is not well-defined.', ml.class_(A), ml.class_(B))
    return X
