"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech2/angles.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def angles(n: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(n, 0)):
        out = ml.ml_empty()
        return out
    elif ml.ml_bool(ml.ml_eq(n, 1)):
        out = ml.ml_mrdivide(ml.pi, 2)
        return out
    m = ml.ml_sub(n, 1)
    out = ml.ml_mrdivide(ml.ml_mtimes(ml.ml_transpose(ml.ml_colon(m, 0, ml.ml_neg(1))), ml.pi), m)
    return out
