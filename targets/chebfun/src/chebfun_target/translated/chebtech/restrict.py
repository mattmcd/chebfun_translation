"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/restrict.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def restrict(f: Any = _UNSET, s: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    if ml.ml_bool(ml.isempty(f)):
        return f
    if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_lt(ml.ml_get(s, 1), ml.ml_neg(1))) or ml.ml_bool(ml.ml_gt(ml.ml_get(s, ml.ml_end(s, 0, 1)), 1)))) or ml.ml_bool(ml.any(ml.ml_le(ml.diff(s), 0))))):
        ml.error('CHEBFUN:CHEBTECH:restrict:badInterval', 'Not a valid interval.')
    elif ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.numel(s), 2)) and ml.ml_bool(ml.all(ml.ml_eq(s, ml.ml_horzcat(ml.ml_neg(1), 1)))))):
        return f
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, f)
    n = _out_0
    m = _out_1
    numInts = ml.ml_sub(ml.numel(s), 1)
    x = f.chebpts(n)
    y = ml.ml_mtimes(ml.ml_mtimes(0.5, ml.ml_horzcat(ml.ml_sub(1, x), ml.ml_add(1, x))), ml.ml_vertcat(ml.ml_get(s, ml.ml_colon(1, ml.ml_sub(ml.ml_end(s, 0, 1), 1))), ml.ml_get(s, ml.ml_colon(2, ml.ml_end(s, 0, 1)))))
    values = ml.feval(f, y)
    if ml.ml_bool(ml.ml_gt(m, 1)):
        numCols = ml.ml_mtimes(m, numInts)
        index = ml.reshape(ml.ml_ctranspose(ml.reshape(ml.ml_colon(1, numCols), numInts, m)), 1, numCols)
        values = ml.ml_get(values, ml.ML_COLON, index)
    coeffs = f.vals2coeffs(values)
    f = ml.ml_setfield(f, 'coeffs', coeffs)
    if ml.ml_bool(ml.ml_gt(numInts, 1)):
        f = ml.mat2cell(f, ml.repmat(m, 1, numInts))
    return f
