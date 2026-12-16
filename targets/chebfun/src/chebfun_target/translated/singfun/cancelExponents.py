"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@singfun/cancelExponents.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def cancelExponents(f: Any = _UNSET) -> Any:
    exps = ml.get(f, 'exponents')
    if ml.ml_bool(ml.ml_gt(ml.size(f, 2), 2)):
        ml.error('CHEBFUN:SINGFUN:cancelExponent:arrayvalued', 'SINGFUN dfoes not support array-valued techs.')
    boundaryVals = ml.ml_horzcat(ml.ml_dispatch('lval', ml.ml_getfield(f, 'smoothPart')), ml.ml_dispatch('rval', ml.ml_getfield(f, 'smoothPart')))
    tol = ml.ml_mtimes(ml.ml_mtimes(100, ml.eps), ml.ml_dispatch('vscale', ml.ml_getfield(f, 'smoothPart')))
    ind = ml.ml_and(ml.ml_lt(exps, 0), ml.ml_lt(ml.abs(boundaryVals), ml.repmat(tol, 1, 2)))
    if ml.ml_bool(ml.any(ind)):
        numRoots = ml.ml_transpose(ml.ml_times(ml.ml_neg(exps), ind))
        f = ml.ml_dispatch('extractBoundaryRoots', f, numRoots)
    return f
