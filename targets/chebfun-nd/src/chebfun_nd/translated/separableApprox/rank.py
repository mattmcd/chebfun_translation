"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/rank.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def rank(f: Any = _UNSET, tol: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, tol) if _a is not _UNSET])
    r = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        r = ml.ml_empty()
        return r
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        tol = 0
    s = ml.svd(f)
    if ml.ml_bool(ml.ml_eq(ml.max(s), 0)):
        r = 0
    else:
        r = ml.find(ml.ml_gt(ml.ml_mrdivide(s, ml.ml_get(s, 1)), tol), 1, 'last')
    return r
