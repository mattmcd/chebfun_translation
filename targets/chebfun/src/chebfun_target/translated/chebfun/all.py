"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/all.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def all(f: Any = _UNSET) -> Any:
    a = ml.ml_empty()
    tol = ml.ml_mtimes(ml.ml_dispatch('vscale', f), ml.eps)
    a = ml.all(ml.ml_gt(ml.abs(ml.ml_getfield(f, 'pointValues')), tol))
    if ml.ml_bool(ml.any(a)):
        r = ml.roots(f, 'nojump')
        if ml.ml_bool(ml.isempty(r)):
            return a
        indNaN = ml.isnan(r)
        noRoots = ml.all(indNaN, 1)
        a = ml.ml_and(a, noRoots)
    return a
