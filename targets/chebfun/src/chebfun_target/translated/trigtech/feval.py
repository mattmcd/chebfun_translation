"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/feval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def feval(f: Any = _UNSET, x: Any = _UNSET) -> Any:
    y = ml.ml_empty()
    if ml.ml_bool(ml.isempty(f)):
        y = ml.ml_empty()
        return y
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, f)
    ignore = _out_0
    m = _out_1
    sizex = ml.size(x)
    ndimsx = ml.ndims(x)
    x = ml.ml_get(x, ml.ML_COLON)
    y = f.horner(x, ml.ml_getfield(f, 'coeffs'), ml.all(ml.ml_getfield(f, 'isReal')))
    if ml.ml_bool((ml.ml_bool(ml.ml_eq(m, 1)) and ml.ml_bool((ml.ml_bool(ml.ml_gt(ndimsx, 2)) or ml.ml_bool(ml.ml_gt(ml.ml_get(sizex, 2), 1)))))):
        y = ml.reshape(y, sizex)
    elif ml.ml_bool((ml.ml_bool(ml.ml_gt(m, 1)) and ml.ml_bool((ml.ml_bool(ml.ml_eq(ndimsx, 2)) or ml.ml_bool(ml.ml_gt(ml.ml_get(sizex, 2), 1)))))):
        y = ml.reshape(y, ml.ml_get(sizex, 1), ml.ml_mrdivide(ml.ml_mtimes(m, ml.numel(x)), ml.ml_get(sizex, 1)))
    return y
