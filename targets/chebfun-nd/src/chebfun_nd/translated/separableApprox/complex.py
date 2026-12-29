"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/complex.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def complex(A: Any = _UNSET, B: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (A, B) if _a is not _UNSET])
    C = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 2)):
        if ml.ml_bool(ml.ml_not(ml.isa(B, 'separableApprox'))):
            ml.error('CHEBFUN:SEPARABLEAPPROX:complex:inputs', 'Second input must be a CHEBFUN2.')
        elif ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isreal(A))) or ml.ml_bool(ml.ml_not(ml.isreal(B))))):
            ml.error('CHEBFUN:SEPARABLEAPPROX:complex:notReal1', 'Inputs must be real valued.')
        C = ml.ml_add(A, ml.ml_mtimes(1j, B))
    else:
        if ml.ml_bool(ml.ml_not(ml.isreal(A))):
            ml.error('CHEBFUN:SEPARABLEAPPROX:complex:notReal2', 'Input must be real valued.')
        C = ml.ml_add(A, ml.ml_mtimes(0, 1j))
    return C
