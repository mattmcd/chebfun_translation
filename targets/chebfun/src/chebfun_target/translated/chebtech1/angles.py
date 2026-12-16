"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebtech1/angles.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def angles(n: Any = _UNSET) -> Any:
    out = ml.ml_empty()
    out = ml.ml_mrdivide(ml.ml_mtimes(ml.ml_transpose(ml.ml_colon(ml.ml_sub(n, 0.5), 0.5, ml.ml_neg(1))), ml.pi), n)
    return out
