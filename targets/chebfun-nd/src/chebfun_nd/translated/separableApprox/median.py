"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/median.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def median(f: Any = _UNSET, dim: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, dim) if _a is not _UNSET])
    g = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        return g
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        dim = 1
    dom = ml.ml_getfield(f, 'domain')
    grid = 2049
    vals = ml.ml_dispatch('sample', f, grid, grid)
    mX = ml.median(vals, dim)
    mX = ml.ml_get(mX, ml.ML_COLON)
    if ml.ml_bool(ml.ml_eq(dim, 1)):
        interval = ml.ml_get(dom, ml.ml_colon(1, 2))
    else:
        interval = ml.ml_get(dom, ml.ml_colon(3, 4))
    g = chebfun(mX, interval)
    g = ml.ml_dispatch('simplify', g, ml.ml_empty(), 'globaltol')
    return g
