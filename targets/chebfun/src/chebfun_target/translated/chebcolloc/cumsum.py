"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebcolloc/cumsum.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def cumsum(disc: Any = _UNSET, m: Any = _UNSET) -> Any:
    C = ml.ml_empty()
    blocks = ml.ml_empty()
    d = ml.ml_getfield(disc, 'domain')
    n = ml.ml_getfield(disc, 'dimension')
    if ml.ml_bool(ml.ml_eq(m, 0)):
        C = ml.eye(ml.sum(n))
    else:
        numIntervals = ml.ml_getfield(disc, 'numIntervals')
        blocks = ml.cell(numIntervals)
        for k in ml.ml_iter(ml.ml_colon(1, numIntervals)):
            len_ = ml.ml_sub(ml.ml_get(d, ml.ml_add(k, 1)), ml.ml_get(d, k))
            blocks = ml.ml_cell_set(blocks, ml.ml_mtimes(disc.cumsummat(ml.ml_get(n, k)), ml.ml_mrdivide(len_, 2)), k)
        C = ml.blkdiag(*ml.ml_cell_expand(blocks))
        offset = 0
        for k in ml.ml_iter(ml.ml_colon(1, numIntervals)):
            row = ml.ml_add(offset, ml.ml_get(n, k))
            cols = ml.ml_add(offset, ml.ml_colon(1, ml.ml_get(n, k)))
            last = ml.ml_get(C, row, cols)
            offset = row
            C = ml.ml_set_cow(C, ml.repmat(last, ml.ml_horzcat(ml.ml_sub(ml.sum(n), offset), 1)), ml.ml_colon(ml.ml_add(offset, 1), ml.ml_end(C, 0, 2)), cols)
        C = ml.ml_mpower(C, m)
    return C
