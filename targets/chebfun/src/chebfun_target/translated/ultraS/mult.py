"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ultraS/mult.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
ultraS = LazySymbol('chebfun_target.translated.ultraS._class', 'ultraS')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mult(A: Any = _UNSET, f: Any = _UNSET, lambda_: Any = _UNSET) -> Any:
    M = ml.ml_empty()
    blocks = ml.ml_empty()
    n = ml.ml_getfield(A, 'dimension')
    d = ml.ml_getfield(A, 'domain')
    f = ml.ml_dispatch('restrict', f, d)
    numIntervals = ml.ml_sub(ml.length(d), 1)
    blocks = ml.cell(numIntervals)
    for k in ml.ml_iter(ml.ml_colon(1, numIntervals)):
        blocks = ml.ml_cell_set(blocks, ultraS.multmat(ml.ml_get(n, k), ml.ml_cell_get(ml.ml_getfield(f, 'funs', False), k), lambda_), k)
    M = ml.blkdiag(*ml.ml_cell_expand(blocks))
    return M
