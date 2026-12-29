"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spinopsphere/reshapeData.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def reshapeData(_unused_0: Any = _UNSET, data: Any = _UNSET, nVars: Any = _UNSET) -> Any:
    if data is not _UNSET:
        data = ml.ml_copy(data)
    N = ml.ml_mrdivide(ml.length(ml.ml_cell_get(data, ml.ml_end(data, 0, 1))), nVars)
    for k in ml.ml_iter(ml.ml_colon(1, ml.length(data))):
        vals = ml.ml_empty()
        for i in ml.ml_iter(ml.ml_colon(1, nVars)):
            idx = ml.ml_add(ml.ml_mtimes(ml.ml_sub(i, 1), N), 1)
            temp = ml.ml_get(ml.ml_cell_get(data, k), ml.ml_colon(idx, ml.ml_sub(ml.ml_add(idx, N), 1)), ml.ML_COLON)
            vals = ml.ml_vertcat(vals, ml.real(ml.ml_get(temp, ml.ml_horzcat(ml.ml_colon(ml.ml_add(ml.floor(ml.ml_mrdivide(N, 2)), 1), N), 1), ml.ML_COLON)))
        data = ml.ml_cell_set(data, vals, k)
    return data
