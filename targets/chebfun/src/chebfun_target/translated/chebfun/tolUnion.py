"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/tolUnion.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def tolUnion(A: Any = _UNSET, B: Any = _UNSET, tol: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (A, B, tol) if _a is not _UNSET])
    C = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 3)):
        tol = ml.ml_mtimes(ml.ml_mtimes(100, ml.eps), ml.max(ml.norm(A, ml.Inf), ml.norm(B, ml.Inf)))
    C = ml.union(A, B)
    ind = ml.find(ml.ml_lt(ml.diff(C), tol))
    C = ml.ml_set_cow(C, ml.ml_mrdivide(ml.ml_add(ml.ml_get(C, ind), ml.ml_get(C, ml.ml_add(ind, 1))), 2), ind)
    C = ml.ml_set_cow(C, ml.ml_empty(), ml.ml_add(ind, 1))
    return C
