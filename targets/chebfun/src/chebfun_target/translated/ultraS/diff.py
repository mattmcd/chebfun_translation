"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ultraS/diff.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
ultraS = LazySymbol('chebfun_target.translated.ultraS._class', 'ultraS')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def diff(A: Any = _UNSET, m: Any = _UNSET) -> Any:
    D = ml.ml_empty()
    blocks = ml.ml_empty()
    d = ml.ml_getfield(A, 'domain')
    n = ml.ml_getfield(A, 'dimension')
    if ml.ml_bool(ml.ml_eq(m, 0)):
        D = ml.speye(ml.sum(n))
    else:
        numIntervals = ml.ml_sub(ml.length(d), 1)
        blocks = ml.cell(numIntervals)
        for k in ml.ml_iter(ml.ml_colon(1, numIntervals)):
            len_ = ml.ml_sub(ml.ml_get(d, ml.ml_add(k, 1)), ml.ml_get(d, k))
            blocks = ml.ml_cell_set(blocks, ml.ml_mtimes(ultraS.diffmat(ml.ml_get(n, k), m), ml.ml_mpower(ml.ml_mrdivide(2, len_), m)), k)
        D = ml.blkdiag(*ml.ml_cell_expand(blocks))
    return D
