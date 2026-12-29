"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun3/iszero.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def iszero(f: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    out_cols = ml.ml_empty()
    out_rows = ml.ml_empty()
    out_tubes = ml.ml_empty()
    _out_0, _out_1, _out_2, _out_3 = ml.ml_call_nargout(4, ml.ml_dispatch, 'tucker', f)
    fCore = _out_0
    fCols = _out_1
    fRows = _out_2
    fTubes = _out_3
    if ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_get(fCore, ml.ML_COLON), ml.inf), 0)):
        out = 1
        return out
    dom = ml.ml_getfield(f, 'domain')
    x = ml.linspace(ml.ml_get(dom, 1), ml.ml_get(dom, 2), 10)
    y = ml.linspace(ml.ml_get(dom, 3), ml.ml_get(dom, 4), 10)
    z = ml.linspace(ml.ml_get(dom, 5), ml.ml_get(dom, 6), 10)
    vals = ml.ml_dispatch('fevalt', f, x, y, z)
    if ml.ml_bool(ml.ml_gt(ml.norm(ml.ml_get(vals, ml.ML_COLON), ml.inf), 0)):
        out = 0
        return out
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.rank, f)
    rk1 = _out_0
    rk2 = _out_1
    rk3 = _out_2
    out_cols = ml.zeros(rk1, 1)
    out_rows = ml.zeros(rk2, 1)
    out_tubes = ml.zeros(rk3, 1)
    for j in ml.ml_iter(ml.ml_colon(1, rk1)):
        out_cols = ml.ml_set_cow(out_cols, ml.ml_dispatch('iszero', ml.ml_get(fCols, ml.ML_COLON, j)), j)
    for j in ml.ml_iter(ml.ml_colon(1, rk2)):
        out_rows = ml.ml_set_cow(out_rows, ml.ml_dispatch('iszero', ml.ml_get(fRows, ml.ML_COLON, j)), j)
    for j in ml.ml_iter(ml.ml_colon(1, rk3)):
        out_tubes = ml.ml_set_cow(out_tubes, ml.ml_dispatch('iszero', ml.ml_get(fTubes, ml.ML_COLON, j)), j)
    out = (ml.ml_bool((ml.ml_bool(ml.all(out_cols)) or ml.ml_bool(ml.all(out_rows)))) or ml.ml_bool(ml.all(out_tubes)))
    return out
