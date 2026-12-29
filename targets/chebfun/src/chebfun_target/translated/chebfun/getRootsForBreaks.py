"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/getRootsForBreaks.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def getRootsForBreaks(f: Any = _UNSET, tol: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        _nargin = len([_a for _a in (f, tol) if _a is not _UNSET])
        rBreaks = ml.ml_empty()
        rAll = ml.ml_empty()
        if ml.ml_bool(ml.ml_eq(_nargin, 1)):
            tol = 0
        rAll = ml.roots(f, 'nozerofun', 'nojump', 'nobreaks')
        rBreaks = ml.sort(ml.ml_get(rAll, ml.ML_COLON))
        rBreaks = ml.ml_set_cow(rBreaks, ml.ml_empty(), ml.isnan(rBreaks))
        rootTol = ml.max(ml.ml_mtimes(ml.eps, ml.ml_dispatch('hscale', f)), tol)
        rBreaks = ml.ml_set_cow(rBreaks, ml.ml_empty(), ml.ml_vertcat(ml.false, ml.ml_lt(ml.diff(rBreaks), rootTol)))
        return ml.ml_return_n(_nargout, rBreaks, rAll)
