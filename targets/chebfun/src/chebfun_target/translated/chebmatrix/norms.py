"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebmatrix/norms.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def norms(A: Any = _UNSET, n: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (A, n) if _a is not _UNSET])
    normA = ml.ml_empty()
    if ml.ml_bool(ml.isempty(A)):
        normA = 0
        return normA
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        n = 'fro'
    s = ml.cellfun((lambda b: ml.min(ml.size(b))), ml.ml_getfield(A, 'blocks'))
    if ml.ml_bool(ml.ml_not(ml.all(ml.isfinite(ml.ml_get(s, ml.ML_COLON))))):
        ml.error('CHEBFUN:CHEBMATRIX:norms:notSupported', 'Norms of a chebmatrix with inf x inf block(s) is not supported.')
    normA = ml.cellfun((lambda n=n: (lambda v: ml.norm(v, n)))(), ml.ml_getfield(A, 'blocks'))
    return normA
