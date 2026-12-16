"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/assignColumns.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def assignColumns(f: Any = _UNSET, colIdx: Any = _UNSET, g: Any = _UNSET) -> Any:
    if f is not _UNSET:
        f = ml.ml_copy(f)
    h = ml.ml_empty()
    if ml.ml_bool(ml.isempty(g)):
        h = f
        h.coeffs = ml.ml_set(h.coeffs, ml.ml_empty(), ml.ML_COLON, colIdx)
        return h
    if ml.ml_bool(ml.ml_gt(ml.length(f), ml.length(g))):
        g = ml.ml_dispatch('prolong', g, ml.length(f))
    elif ml.ml_bool(ml.ml_gt(ml.length(g), ml.length(f))):
        f = ml.ml_dispatch('prolong', f, ml.length(g))
    h = f
    h.coeffs = ml.ml_set(h.coeffs, g.coeffs, ml.ML_COLON, colIdx)
    h = ml.ml_setfield(h, 'ishappy', (ml.ml_bool(f.ishappy) and ml.ml_bool(g.ishappy)))
    return h
