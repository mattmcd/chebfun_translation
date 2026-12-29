"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/minandmax2est.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def minandmax2est(f: Any = _UNSET, N: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, N) if _a is not _UNSET])
    mM = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        mM = ml.ml_horzcat(0, 0)
        return mM
    if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 2)) or ml.ml_bool(ml.isempty(N)))):
        N = 33
    vals = ml.ml_dispatch('sample', f, N, N)
    vals = ml.ml_get(vals, ml.ML_COLON)
    mM = ml.ml_horzcat(ml.min(vals), ml.max(vals))
    return mM
