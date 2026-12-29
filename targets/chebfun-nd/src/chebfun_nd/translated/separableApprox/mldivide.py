"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/mldivide.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mldivide(f: Any = _UNSET, g: Any = _UNSET) -> Any:
    h = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        h = f
        return h
    elif ml.ml_bool(ml.isempty(g)):
        h = g
        return h
    if ml.ml_bool(ml.ml_not(ml.isa(f, 'double'))):
        ml.error('CHEBFUN:SEPARABLEAPPROX:mldivide:nonScalar', 'Division must be by a scalar.')
    h = ml.ml_ldivide(f, g)
    return h
