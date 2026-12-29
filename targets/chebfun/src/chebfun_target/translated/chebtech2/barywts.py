"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech2/barywts.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def barywts(n: Any = _UNSET) -> Any:
    v = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(n, 0)):
        v = ml.ml_empty()
    elif ml.ml_bool(ml.ml_eq(n, 1)):
        v = 1
    else:
        v = ml.ml_vertcat(ml.ones(ml.ml_sub(n, 1), 1), 0.5)
        v = ml.ml_set_cow(v, ml.ml_neg(1), ml.ml_colon(ml.ml_sub(ml.ml_end(v, 0, 1), 1), 1, ml.ml_neg(2)))
        v = ml.ml_set_cow(v, ml.ml_mtimes(0.5, ml.ml_get(v, 1)), 1)
    return v
