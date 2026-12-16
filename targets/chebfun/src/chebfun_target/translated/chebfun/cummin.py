"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebfun/cummin.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def cummin(f: Any = _UNSET) -> Any:
    g = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        return g
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, f)
    rows = _out_0
    cols = _out_1
    if ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(rows, ml.Inf)) and ml.ml_bool(ml.ml_gt(cols, 1)))) or ml.ml_bool((ml.ml_bool(ml.ml_eq(cols, ml.Inf)) and ml.ml_bool(ml.ml_gt(rows, 1)))))):
        ml.error('CHEBFUN:CHEBFUN:cummin:quasi', 'CUMMIN does not currently support quasimatrices.')
    g = ml.ml_neg(ml.ml_dispatch('cummax', ml.ml_neg(f)))
    return g
