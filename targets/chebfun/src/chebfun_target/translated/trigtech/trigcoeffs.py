"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/trigcoeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def trigcoeffs(f: Any = _UNSET, N: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (f, N) if _a is not _UNSET])
    out = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 1)):
        N = ml.length(f)
    if ml.ml_bool((ml.ml_bool(ml.isempty(N)) or ml.ml_bool(ml.ml_le(N, 0)))):
        out = ml.ml_empty()
        return out
    c = ml.ml_getfield(f, 'coeffs')
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, c)
    numCoeffs = _out_0
    numCols = _out_1
    fIsEven = ml.ml_eq(ml.mod(numCoeffs, 2), 0)
    NisEven = ml.ml_eq(ml.mod(N, 2), 0)
    if ml.ml_bool(ml.ml_lt(numCoeffs, N)):
        c = ml.ml_vertcat(ml.zeros(ml.ceil(ml.ml_mrdivide(ml.ml_sub(N, numCoeffs), 2)), numCols), c, ml.zeros(ml.ceil(ml.ml_mrdivide(ml.ml_sub(N, numCoeffs), 2)), numCols))
    numCoeffs = ml.size(c, 1)
    if ml.ml_bool(fIsEven):
        constIndex = ml.ml_add(ml.ml_mrdivide(numCoeffs, 2), 1)
    else:
        constIndex = ml.ml_mrdivide(ml.ml_add(numCoeffs, 1), 2)
    if ml.ml_bool(NisEven):
        id = ml.ml_colon(ml.ml_sub(constIndex, ml.ml_mrdivide(N, 2)), ml.ml_add(constIndex, ml.ml_sub(ml.ml_mrdivide(N, 2), 1)))
        out = ml.ml_get(c, id, ml.ML_COLON)
        if ml.ml_bool(ml.ml_lt(ml.ml_get(id, ml.ml_end(id, 0, 1)), numCoeffs)):
            out = ml.ml_set_cow(out, ml.ml_add(ml.ml_get(out, 1, ml.ML_COLON), ml.ml_get(c, ml.ml_add(ml.ml_get(id, ml.ml_end(id, 0, 1)), 1), ml.ML_COLON)), 1, ml.ML_COLON)
    else:
        id = ml.ml_colon(ml.ml_sub(constIndex, ml.ml_mrdivide(ml.ml_sub(N, 1), 2)), ml.ml_add(constIndex, ml.ml_mrdivide(ml.ml_sub(N, 1), 2)))
        out = ml.ml_get(c, id, ml.ML_COLON)
    return out
