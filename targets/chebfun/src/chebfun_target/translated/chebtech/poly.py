"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech/poly.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def poly(f: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    tn = ml.ml_empty()
    tnold1 = ml.ml_empty()
    tnold2 = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        out = ml.ml_empty()
        return out
    coeffs = ml.flipud(ml.ml_getfield(f, 'coeffs'))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, coeffs)
    n = _out_0
    m = _out_1
    if ml.ml_bool(ml.ml_eq(n, 1)):
        out = coeffs
    elif ml.ml_bool(ml.ml_eq(n, 2)):
        out = ml.ml_transpose(coeffs)
    else:
        tn = ml.zeros(m, n)
        tnold1 = tn
        tnold1 = ml.ml_set_cow(tnold1, 1, ml.ML_COLON, 2)
        tnold2 = tn
        tnold2 = ml.ml_set_cow(tnold2, 1, ml.ML_COLON, 1)
        zer = ml.zeros(m, 1)
        coeffs = ml.ml_transpose(coeffs)
        out = ml.zeros(m, n)
        out = ml.ml_set_cow(out, ml.ml_add(ml.ml_horzcat(zer, ml.ml_times(ml.ml_get(coeffs, ml.ML_COLON, ml.ml_end(coeffs, 1, 2)), ml.ml_get(tnold2, ml.ML_COLON, 1))), ml.bsxfun(ml.ml_times, ml.ml_get(coeffs, ml.ML_COLON, ml.ml_sub(ml.ml_end(coeffs, 1, 2), 1)), ml.ml_get(tnold1, ml.ML_COLON, ml.ml_horzcat(2, 1)))), ml.ML_COLON, ml.ml_horzcat(1, 2))
        for k in ml.ml_iter(ml.ml_colon(3, n)):
            tn = ml.ml_set_cow(tn, ml.ml_sub(ml.ml_horzcat(zer, ml.ml_mtimes(2, ml.ml_get(tnold1, ml.ML_COLON, ml.ml_colon(1, ml.ml_sub(k, 1))))), ml.ml_horzcat(ml.ml_get(tnold2, ml.ML_COLON, ml.ml_colon(1, ml.ml_sub(k, 2))), zer, zer)), ml.ML_COLON, ml.ml_colon(1, k))
            out = ml.ml_set_cow(out, ml.ml_add(ml.bsxfun(ml.ml_times, ml.ml_get(coeffs, ml.ML_COLON, ml.ml_add(ml.ml_sub(ml.ml_end(coeffs, 1, 2), k), 1)), ml.ml_get(tn, ml.ML_COLON, ml.ml_colon(k, 1, ml.ml_neg(1)))), ml.ml_horzcat(zer, ml.ml_get(out, ml.ML_COLON, ml.ml_colon(1, ml.ml_sub(k, 1))))), ml.ML_COLON, ml.ml_colon(1, k))
            tnold2 = tnold1
            tnold1 = tn
    return out
