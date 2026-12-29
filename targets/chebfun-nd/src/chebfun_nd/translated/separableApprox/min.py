"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/min.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def min(f: Any = _UNSET, g: Any = _UNSET, dim: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, g, dim) if _a is not _UNSET])
    if ml.ml_bool(ml.isempty(f)):
        ml.error('CHEBFUN:SEPARABLEAPPROX:min:input', 'SEPARABLEAPPROX is empty')
    if ml.ml_bool(ml.ml_lt(_nargin, 2)):
        g = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 3)):
        dim = 1
    if ml.ml_bool((ml.ml_bool(ml.ml_gt(_nargin, 1)) and ml.ml_bool(ml.ml_not(ml.isempty(g))))):
        ml.error('CHEBFUN:SEPARABLEAPPROX:min:twoSeparableApproxInputs', 'Unable to minimise two SEPARABLEAPPROX objects.')
    g = ml.ml_neg(ml.max(ml.ml_neg(f), ml.ml_empty(), dim))
    return g
