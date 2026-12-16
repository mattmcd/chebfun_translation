"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/legcoeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
cheb2leg = LazySymbol('chebfun_target.translated.cheb2leg', 'cheb2leg')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def legcoeffs(f: Any = _UNSET, n: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, n) if _a is not _UNSET])
    b = ml.ml_empty()
    b = cheb2leg(ml.ml_getfield(f, 'coeffs'))
    if ml.ml_bool(ml.ml_gt(_nargin, 1)):
        s = ml.size(b)
        if ml.ml_bool(ml.ml_gt(ml.ml_get(s, 1), n)):
            b = ml.ml_get(b, ml.ml_colon(1, n), ml.ML_COLON)
        else:
            b = ml.ml_vertcat(b, ml.zeros(ml.ml_sub(n, ml.ml_get(s, 1)), ml.ml_get(s, 2)))
    return b
