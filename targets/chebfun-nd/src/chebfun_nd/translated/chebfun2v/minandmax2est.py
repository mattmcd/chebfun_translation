"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun2v/minandmax2est.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def minandmax2est(f: Any = _UNSET, N: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, N) if _a is not _UNSET])
    box = ml.ml_empty()
    box = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        return box
    if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 2)) or ml.ml_bool(ml.isempty(N)))):
        N = 33
    for jj in ml.ml_iter(ml.ml_colon(1, ml.ml_getfield(f, 'nComponents'))):
        box = ml.ml_horzcat(box, ml.ml_dispatch('minandmax2est', ml.ml_cell_get(ml.ml_getfield(f, 'components', False), jj), N))
    return box
