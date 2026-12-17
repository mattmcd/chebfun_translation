"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ultraS/convert.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
ultraS = LazySymbol('chebfun_target.translated.ultraS._class', 'ultraS')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def convert(A: Any = _UNSET, K1: Any = _UNSET, K2: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (A, K1, K2) if _a is not _UNSET])
    S = ml.ml_empty()
    blocks = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 3)):
        K2 = ml.ml_getfield(A, 'outputSpace')
    d = ml.ml_getfield(A, 'domain')
    n = ml.ml_getfield(A, 'dimension')
    numIntervals = ml.ml_sub(ml.length(d), 1)
    blocks = ml.cell(numIntervals)
    for k in ml.ml_iter(ml.ml_colon(1, numIntervals)):
        blocks = ml.ml_cell_set(blocks, ultraS.convertmat(ml.ml_get(n, k), K1, K2), k)
    S = ml.blkdiag(*ml.ml_cell_expand(blocks))
    return S
