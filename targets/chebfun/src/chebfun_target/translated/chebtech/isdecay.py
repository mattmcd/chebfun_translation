"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/isdecay.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def isdecay(f: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    rootsLeft = ml.ml_empty()
    rootsRight = ml.ml_empty()
    out = ml.zeros(2, ml.size(f, 2))
    tol = ml.ml_mtimes(ml.ml_mtimes(1e2, ml.eps), ml.ml_dispatch('vscale', f))
    if ml.ml_bool(ml.ml_eq(ml.length(f), 1)):
        mask = ml.ml_or(ml.ml_lt(ml.ml_getfield(f, 'coeffs'), tol), ml.ml_eq(ml.ml_getfield(f, 'coeffs'), 0))
        if ml.ml_bool(ml.any(mask)):
            out = ml.ml_set_cow(out, 1, ml.ML_COLON, mask)
        return out
    rootsLeft = ml.zeros(2, ml.size(f, 2))
    maskLeft = ml.ml_lt(ml.abs(ml.get(f, 'lval')), tol)
    if ml.ml_bool(ml.any(maskLeft)):
        rootsLeft = ml.ml_set_cow(rootsLeft, 1, 1, maskLeft)
        g = ml.ml_dispatch('extractBoundaryRoots', f, rootsLeft)
        mask = ml.ml_lt(ml.abs(ml.get(g, 'lval')), ml.ml_mtimes(1e4, tol))
        if ml.ml_bool(ml.any(mask)):
            out = ml.ml_set_cow(out, 1, 1, mask)
    rootsRight = ml.zeros(2, ml.size(f, 2))
    maskRight = ml.ml_lt(ml.abs(ml.get(f, 'rval')), tol)
    if ml.ml_bool(ml.any(maskRight)):
        rootsRight = ml.ml_set_cow(rootsRight, 1, 2, maskRight)
        g = ml.ml_dispatch('extractBoundaryRoots', f, rootsRight)
        mask = ml.ml_lt(ml.abs(ml.get(g, 'rval')), ml.ml_mtimes(1e4, tol))
        if ml.ml_bool(ml.any(mask)):
            out = ml.ml_set_cow(out, 1, 2, mask)
    return out
