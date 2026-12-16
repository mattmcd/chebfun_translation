"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/prod.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def prod(F: Any = _UNSET, dim: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (F, dim) if _a is not _UNSET])
    out = ml.ml_empty()
    if ml.ml_bool(ml.ml_getfield(ml.ml_get(F, 1), 'isTransposed')):
        continuousDim = 2
    else:
        continuousDim = 1
    if ml.ml_bool(ml.ml_lt(_nargin, 2)):
        dim = continuousDim
    if ml.ml_bool(ml.ml_eq(dim, continuousDim)):
        out = ml.exp(ml.sum(ml.log(F), dim))
    else:
        out = prodDiscrete(F)
    return out

def prodDiscrete(f: Any = _UNSET) -> Any:
    f = ml.ml_dispatch('cheb2quasi', f)
    p = ml.ml_get(f, 1)
    for k in ml.ml_iter(ml.ml_colon(2, ml.numel(f))):
        p = ml.ml_times(p, ml.ml_get(f, k))
    f = p
    return f
