"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@unbndfun/mrdivide.m via matlab-backends (NumPy)."""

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
        ml.error('CHEBFUN:UNBNDFUN:mrdivide:size', 'Matrix dimensions must agree.')
    elif ml.ml_bool(ml.isa(B, 'double')):
        if ml.ml_bool(ml.isscalar(B)):
            X = A
            X = ml.ml_setfield(X, 'onefun', ml.ml_mrdivide(ml.ml_getfield(X, 'onefun'), B))
        else:
            X = A
            X = ml.ml_setfield(X, 'onefun', ml.ml_mrdivide(ml.ml_getfield(A, 'onefun'), B))
    elif ml.ml_bool(ml.isa(A, 'double')):
        ml.error('CHEBFUN:UNBNDFUN:mrdivide:doubleDivUnbndfun', ml.ml_horzcat('/ does not support the division of a numerical matrix divided by ', 'by an UNBNDFUN.'))
    elif ml.ml_bool((ml.ml_bool(ml.isa(B, 'unbndfun')) and ml.ml_bool(ml.isa(A, 'unbndfun')))):
        ml.error('CHEBFUN:UNBNDFUN:mrdivide:unbndfunDivUnbndfun', 'Use ./ to divide UNBNDFUN by an UNBNDFUN.')
    else:
        ml.error('CHEBFUN:UNBNDFUN:mrdivide:badArg', '%s/%s is not well-defined.', ml.class_(A), ml.class_(B))
    return X
