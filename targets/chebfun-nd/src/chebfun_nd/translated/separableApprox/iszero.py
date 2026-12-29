"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@separableApprox/iszero.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def iszero(f: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    out_cols = ml.ml_empty()
    out_rows = ml.ml_empty()
    pivots = ml.ml_getfield(f, 'pivotValues')
    cols = ml.ml_getfield(f, 'cols')
    rows = ml.ml_getfield(f, 'rows')
    if ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_rdivide(1, pivots), ml.inf), 0)):
        out = 1
        return out
    dom = ml.ml_getfield(f, 'domain')
    x = ml.linspace(ml.ml_get(dom, 1), ml.ml_get(dom, 2), 10)
    y = ml.linspace(ml.ml_get(dom, 3), ml.ml_get(dom, 4), 10)
    vals = ml.ml_dispatch('fevalm', f, x, y)
    if ml.ml_bool(ml.ml_gt(ml.norm(vals, ml.inf), 0)):
        out = 0
        return out
    rk = ml.length(pivots)
    out_cols = ml.zeros(ml.length(pivots), 1)
    out_rows = ml.zeros(ml.length(pivots), 1)
    for j in ml.ml_iter(ml.ml_colon(1, rk)):
        out_cols = ml.ml_set_cow(out_cols, ml.ml_dispatch('iszero', ml.ml_get(cols, ml.ML_COLON, j)), j)
        out_rows = ml.ml_set_cow(out_rows, ml.ml_dispatch('iszero', ml.ml_get(rows, ml.ML_COLON, j)), j)
    bolslices = (ml.ml_bool(ml.all(out_cols)) or ml.ml_bool(ml.all(out_rows)))
    out = bolslices
    return out
