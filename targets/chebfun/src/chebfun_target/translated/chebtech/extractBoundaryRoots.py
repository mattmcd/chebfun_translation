"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/extractBoundaryRoots.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def extractBoundaryRoots(f: Any = _UNSET, numRoots: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (f, numRoots) if _a is not _UNSET])
        if f is not _UNSET:
            f = ml.ml_copy(f)
        if numRoots is not _UNSET:
            numRoots = ml.ml_copy(numRoots)
        rootsLeft = ml.ml_empty()
        rootsRight = ml.ml_empty()
        D = ml.ml_empty()
        c = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 1)):
            numRoots = ml.ml_empty()
        m = ml.size(f, 2)
        rootsLeft = ml.zeros(1, m)
        rootsRight = ml.zeros(1, m)
        tol = ml.ml_mtimes(ml.ml_mtimes(1e3, ml.ml_dispatch('vscale', f)), ml.eps)
        endValues = ml.abs(ml.feval(f, ml.ml_vertcat(ml.ml_neg(1), 1)))
        if ml.ml_bool(ml.all(ml.ml_gt(ml.min(endValues, ml.ml_empty(), 1), tol))):
            return ml.ml_return_n(_nargout, f, rootsLeft, rootsRight)
        c = ml.ml_getfield(f, 'coeffs')
        while ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(_nargin, 1)) and ml.ml_bool(ml.any(ml.ml_le(ml.min(endValues, ml.ml_empty(), 1), tol))))) or ml.ml_bool((ml.ml_bool(ml.ml_gt(_nargin, 1)) and ml.ml_bool(ml.any(ml.any(ml.ml_gt(numRoots, 0)))))))):
            if ml.ml_bool(ml.ml_eq(_nargin, 1)):
                if ml.ml_bool(ml.any(ml.ml_le(ml.ml_get(endValues, 1, ml.ML_COLON), tol))):
                    sgn = 1
                    ind = ml.find(ml.ml_le(ml.ml_get(endValues, 1, ml.ML_COLON), tol))
                    rootsLeft = ml.ml_set_cow(rootsLeft, ml.ml_add(ml.ml_get(rootsLeft, ind), 1), ind)
                else:
                    sgn = ml.ml_neg(1)
                    ind = ml.find(ml.ml_le(ml.ml_get(endValues, 2, ml.ML_COLON), tol))
                    rootsRight = ml.ml_set_cow(rootsRight, ml.ml_add(ml.ml_get(rootsRight, ind), 1), ind)
            else:
                if ml.ml_bool(ml.any(ml.ml_get(numRoots, 1, ml.ML_COLON))):
                    ind = ml.ml_le(ml.ml_get(endValues, 1, ml.ML_COLON), tol)
                    indNumRoots = ml.ml_gt(ml.ml_get(numRoots, 1, ml.ML_COLON), 0)
                    if ml.ml_bool(ml.ml_eq(ind, indNumRoots)):
                        sgn = 1
                        numRoots = ml.ml_set_cow(numRoots, ml.ml_sub(ml.ml_get(numRoots, 1, ind), 1), 1, ind)
                        rootsLeft = ml.ml_add(rootsLeft, 1)
                    else:
                        numRoots = ml.ml_set_cow(numRoots, 0, 1, ml.ML_COLON)
                        continue
                elif ml.ml_bool(ml.any(ml.ml_get(numRoots, 2, ml.ML_COLON))):
                    ind = ml.ml_le(ml.ml_get(endValues, 2, ml.ML_COLON), tol)
                    indNumRoots = ml.ml_gt(ml.ml_get(numRoots, 2, ml.ML_COLON), 0)
                    if ml.ml_bool(ml.ml_eq(ind, indNumRoots)):
                        sgn = ml.ml_neg(1)
                        numRoots = ml.ml_set_cow(numRoots, ml.ml_sub(ml.ml_get(numRoots, 2, ind), 1), 2, ind)
                        rootsRight = ml.ml_add(rootsRight, 1)
                    else:
                        numRoots = ml.ml_set_cow(numRoots, 0, 2, ml.ML_COLON)
                        continue
            n = ml.length(f)
            e = ml.ones(ml.ml_sub(n, 1), 1)
            D = ml.spdiags(ml.ml_horzcat(ml.ml_mtimes(0.5, e), ml.ml_mtimes(sgn, e), ml.ml_mtimes(0.5, e)), ml.ml_colon(0, 2), ml.ml_sub(n, 1), ml.ml_sub(n, 1))
            D = ml.ml_set_cow(D, 1, 1)
            c = ml.ml_set_cow(c, ml.ml_mtimes(sgn, ml.ml_mldivide(D, ml.ml_get(c, ml.ml_colon(2, ml.ml_end(c, 0, 2)), ind))), ml.ml_colon(1, ml.ml_sub(ml.ml_end(c, 0, 2), 1)), ind)
            c = ml.ml_set_cow(c, 0, ml.ml_end(c, 0, 2), ind)
            f = ml.ml_setfield(f, 'coeffs', c)
            endValues = ml.abs(ml.feval(f, ml.ml_vertcat(ml.ml_neg(1), 1)))
            tol = ml.ml_mtimes(1e2, tol)
        f = ml.ml_dispatch('simplify', f)
        return ml.ml_return_n(_nargout, f, rootsLeft, rootsRight)
