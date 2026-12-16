"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/realsqrt.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def realsqrt(X: Any = _UNSET) -> Any:
    R = ml.ml_empty()
    if ml.ml_bool(ml.ml_not(ml.isreal(X))):
        ml.error('CHEBFUN:CHEBFUN:realsqrt:complexRes', 'REALSQRT produced complex result.')
    R = ml.sqrt(X)
    if ml.ml_bool(ml.ml_lt(ml.ml_dispatch('normest', ml.imag(R)), ml.ml_mtimes(100, ml.max(ml.ml_mtimes(ml.eps, ml.ml_dispatch('vscale', R)))))):
        R = ml.real(R)
    if ml.ml_bool(ml.ml_not(ml.isreal(R))):
        ml.error('CHEBFUN:CHEBFUN:realsqrt:complexRes', 'REALSQRT produced complex result.')
    return R
