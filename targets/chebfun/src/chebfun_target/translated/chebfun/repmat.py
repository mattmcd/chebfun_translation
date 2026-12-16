"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/repmat.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def repmat(f: Any = _UNSET, M: Any = _UNSET, N: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, M, N) if _a is not _UNSET])
    G = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 2)):
        if ml.ml_bool(ml.ml_ne(ml.length(M), 2)):
            ml.error('CHEBFUN:CHEBFUN:repmat:notEnoughInputs', 'Requires REPMAT(F, M, N) or REPMAT(F, [M, N]).')
        N = ml.ml_get(M, 2)
        M = ml.ml_get(M, 1)
    if ml.ml_bool(ml.ml_getfield(ml.ml_get(f, 1), 'isTransposed')):
        if ml.ml_bool(ml.ml_ne(N, 1)):
            ml.error('CHEBFUN:CHEBFUN:repmat:row', 'Use REPMAT(F, M, 1) to replicate and tile row CHEBFUN objects.')
        else:
            G = ml.repmat(ml.ml_cell((f,)), M, 1)
            G = ml.ml_vertcat(*ml.ml_cell_expand(G))
    else:
        if ml.ml_bool(ml.ml_ne(M, 1)):
            ml.error('CHEBFUN:CHEBFUN:repmat:col', 'Use REPMAT(F, 1, N) to replicate and tile column CHEBFUN objects.')
        else:
            G = ml.repmat(ml.ml_cell((f,)), 1, N)
            G = ml.ml_horzcat(*ml.ml_cell_expand(G))
    return G
