"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ultraS/toValues.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def toValues(disc: Any = _UNSET, f: Any = _UNSET, flag: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (disc, f, flag) if _a is not _UNSET])
    fx = ml.ml_empty()
    c = ml.ml_empty()
    if ml.ml_bool(ml.isnumeric(f)):
        fx = f
        return fx
    dom = ml.ml_getfield(disc, 'domain')
    numInts = ml.ml_getfield(disc, 'numIntervals')
    dim = ml.ml_getfield(disc, 'dimension')
    f = ml.ml_dispatch('restrict', f, dom)
    c = ml.cell(numInts, 1)
    for k in ml.ml_iter(ml.ml_colon(1, numInts)):
        c = ml.ml_cell_set(c, ml.chebcoeffs(ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), k), ml.ml_get(dim, k)), k)
    c = ml.cell2mat(c)
    if ml.ml_bool((ml.ml_bool(ml.ml_lt(_nargin, 3)) or ml.ml_bool(ml.ml_not(flag)))):
        S = ml.ml_dispatch('convert', disc, 0, ml.ml_getfield(disc, 'outputSpace'))
        fx = ml.ml_mtimes(S, c)
    else:
        fx = c
    return fx
