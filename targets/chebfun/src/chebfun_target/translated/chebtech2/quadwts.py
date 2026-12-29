"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech2/quadwts.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def quadwts(n: Any = _UNSET) -> Any:
    w = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(n, 0)):
        w = ml.ml_empty()
    elif ml.ml_bool(ml.ml_eq(n, 1)):
        w = 2
    else:
        c = ml.ml_rdivide(2, ml.ml_horzcat(1, ml.ml_sub(1, ml.ml_power(ml.ml_colon(2, ml.ml_sub(n, 1), 2), 2))))
        c = ml.ml_horzcat(c, ml.ml_get(c, ml.ml_colon(ml.floor(ml.ml_mrdivide(n, 2)), 2, ml.ml_neg(1))))
        w = ml.ifft(c)
        w = ml.ml_set_cow(w, ml.ml_mrdivide(ml.ml_get(w, 1), 2), ml.ml_horzcat(1, n))
    return w
