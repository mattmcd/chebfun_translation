"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebmatrix/norm.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def norm(A: Any = _UNSET, n: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (A, n) if _a is not _UNSET])
    normA = ml.ml_empty()
    if ml.ml_bool(ml.isempty(A)):
        normA = 0
        return normA
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        n = 'fro'
    s = ml.cellfun((lambda b: ml.min(ml.size(b))), ml.ml_getfield(A, 'blocks'))
    t = ml.cellfun((lambda b: (ml.ml_bool(ml.isa(b, 'chebfun2')) or ml.ml_bool(ml.isa(b, 'chebfun3')))), ml.ml_getfield(A, 'blocks'))
    if ml.ml_bool(ml.ml_not(ml.all(ml.isfinite(ml.ml_get(s, ml.ML_COLON))))):
        if ml.ml_bool(ml.ml_not(ml.any(t))):
            ml.error('CHEBFUN:CHEBMATRIX:norm:notSupported', 'Norm of a chebmatrix with operator block(s) is not supported.')
    _switch_val = n
    if ml.ml_bool(ml.ml_eq(_switch_val, 'fro')) or ml.ml_bool(ml.ml_eq(_switch_val, 2)):
        normA = ml.cellfun((lambda v: ml.norm(v, 2)), ml.ml_getfield(A, 'blocks'))
        normA = ml.sqrt(ml.sum(ml.ml_power(ml.ml_get(normA, ml.ML_COLON), 2)))
    elif ml.ml_bool(ml.ml_eq(_switch_val, ml.inf)) or ml.ml_bool(ml.ml_eq(_switch_val, 'inf')):
        normA = ml.cellfun((lambda v: ml.norm(v, ml.inf)), ml.ml_getfield(A, 'blocks'))
        normA = ml.max(ml.ml_get(normA, ml.ML_COLON))
    elif ml.ml_bool(ml.ml_eq(_switch_val, ml.ml_neg(ml.inf))) or ml.ml_bool(ml.ml_eq(_switch_val, '-inf')):
        normA = ml.cellfun((lambda v: ml.norm(v, ml.ml_neg(ml.inf))), ml.ml_getfield(A, 'blocks'))
        normA = ml.min(ml.ml_get(normA, ml.ML_COLON))
    else:
        if ml.ml_bool(ml.ml_not(ml.ischar(n))):
            n = ml.num2str(n)
        ml.error('CHEBFUN:CHEBMATRIX:norm:unknown', "unsupported norm type '%s'", n)
    return normA
