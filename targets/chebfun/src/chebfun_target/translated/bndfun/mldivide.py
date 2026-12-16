"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@bndfun/mldivide.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mldivide(A: Any = _UNSET, B: Any = _UNSET) -> Any:
    X = ml.ml_empty()
    if ml.ml_bool((ml.ml_bool(ml.ml_not(ml.isa(A, 'bndfun'))) or ml.ml_bool(ml.ml_not(ml.isa(B, 'bndfun'))))):
        ml.error('CHEBFUN:BNDFUN:mldivide:bndfunMldivideUnknown', 'Arguments to BNDFUN mldivide must both be BNDFUN objects')
    X = ml.ml_mldivide(ml.ml_getfield(A, 'onefun'), ml.ml_getfield(B, 'onefun'))
    return X
