"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebmatrix/deflationFun.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def deflationFun(Nu: Any = _UNSET, u: Any = _UNSET, r: Any = _UNSET, p: Any = _UNSET, alp: Any = _UNSET, type: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (Nu, u, r, p, alp, type) if _a is not _UNSET])
    out = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 5)):
        type = 'L2'
    rBlocks = ml.ml_getfield(r, 'blocks')
    normFun = 1
    if ml.ml_bool(ml.strcmp(type, 'L2')):
        for rCounter in ml.ml_iter(ml.ml_colon(1, ml.length(r))):
            normFun = ml.ml_mtimes(normFun, ml.ml_mpower(ml.norm(ml.ml_sub(u, ml.ml_cell_get(rBlocks, rCounter)), 'fro'), 2))
    else:
        for rCounter in ml.ml_iter(ml.ml_colon(1, ml.length(r))):
            ur = ml.ml_sub(u, ml.ml_cell_get(rBlocks, rCounter))
            normFun = ml.ml_mtimes(normFun, ml.ml_add(ml.ml_mpower(ml.norm(ur, 'fro'), 2), ml.ml_mpower(ml.norm(ml.diff(ur), 'fro'), 2)))
    normFun = ml.ml_mpower(normFun, ml.ml_mrdivide(p, 2))
    out = ml.ml_mtimes(Nu, ml.ml_add(ml.ml_mrdivide(1, normFun), alp))
    return out
