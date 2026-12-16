"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/extractColumns.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def extractColumns(f: Any = _UNSET, colIdx: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    f = ml.ml_setfield(f, 'values', ml.ml_get(ml.ml_getfield(f, 'values', False), ml.ML_COLON, colIdx))
    f = ml.ml_setfield(f, 'coeffs', ml.ml_get(ml.ml_getfield(f, 'coeffs', False), ml.ML_COLON, colIdx))
    f = ml.ml_setfield(f, 'isReal', ml.ml_get(ml.ml_getfield(f, 'isReal', False), colIdx))
    return f
