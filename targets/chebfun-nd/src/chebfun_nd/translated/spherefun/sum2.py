"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spherefun/sum2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def sum2(f: Any = _UNSET) -> Any:
    v = ml.ml_empty()
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.ml_dispatch, 'cdr', f)
    cols = _out_0
    d = _out_1
    rows = _out_2
    if ml.ml_bool(ml.isempty(ml.ml_getfield(f, 'idxPlus'))):
        v = 0
        return v
    cols = ml.ml_get(cols, ml.ML_COLON, ml.ml_getfield(f, 'idxPlus'))
    rows = ml.ml_get(rows, ml.ML_COLON, ml.ml_getfield(f, 'idxPlus'))
    d = ml.ml_transpose(ml.diag(ml.ml_get(d, ml.ml_getfield(f, 'idxPlus'), ml.ml_getfield(f, 'idxPlus'))))
    intRows = ml.sum(rows)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.ml_dispatch, 'trigcoeffs', cols)
    a = _out_0
    ignore = _out_1
    k = ml.ml_transpose(ml.ml_colon(0, ml.ml_sub(ml.size(a, 1), 1)))
    intFactor = ml.ml_rdivide(2, ml.ml_sub(1, ml.ml_power(ml.ml_get(k, ml.ml_colon(1, ml.ml_end(k, 0, 1), 2)), 2)))
    intCols = ml.sum(ml.bsxfun(ml.ml_times, ml.ml_get(a, ml.ml_colon(1, ml.ml_end(a, 0, 2), 2), ml.ML_COLON), intFactor))
    v = ml.sum(ml.ml_times(ml.ml_times(d, intRows), intCols))
    return v
