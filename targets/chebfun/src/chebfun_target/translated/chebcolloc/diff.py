"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebcolloc/diff.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def diff(disc: Any = _UNSET, m: Any = _UNSET) -> Any:
    D = ml.ml_empty()
    Dn = ml.ml_empty()
    blocks = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(m, 0)):
        D = ml.eye(ml.sum(ml.ml_getfield(disc, 'dimension')))
    else:
        numIntervals = ml.ml_getfield(disc, 'numIntervals')
        n = ml.ml_getfield(disc, 'dimension')
        d = ml.ml_getfield(disc, 'domain')
        lengths = ml.diff(d)
        nUnique = ml.unique(n)
        Dn = ml.cell(ml.max(nUnique))
        for nn in ml.ml_iter(nUnique):
            Dn = ml.ml_cell_set(Dn, disc.diffmat(nn, m), nn)
        blocks = ml.cell(numIntervals)
        for k in ml.ml_iter(ml.ml_colon(1, numIntervals)):
            blocks = ml.ml_cell_set(blocks, ml.ml_mtimes(ml.ml_cell_get(Dn, ml.ml_get(n, k)), ml.ml_mpower(ml.ml_mrdivide(2, ml.ml_get(lengths, k)), m)), k)
        D = ml.blkdiag(*ml.ml_cell_expand(blocks))
    return D
