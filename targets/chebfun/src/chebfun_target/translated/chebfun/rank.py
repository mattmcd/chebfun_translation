"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/rank.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def rank(A: Any = _UNSET, tol: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (A, tol) if _a is not _UNSET])
    r = ml.ml_empty()
    s = ml.svd(A)
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        tol = ml.max(ml.ml_mtimes(ml.length(A), ml.ml_eps(ml.max(s))), ml.ml_mtimes(ml.ml_dispatch('vscale', A), ml.eps))
    r = ml.sum(ml.ml_gt(s, tol))
    return r
