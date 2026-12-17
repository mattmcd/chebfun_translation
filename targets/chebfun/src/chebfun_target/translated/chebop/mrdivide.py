"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop/mrdivide.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def mrdivide(A: Any = _UNSET, B: Any = _UNSET) -> Any:
    C = ml.ml_empty()
    if ml.ml_bool(ml.isnumeric(B)):
        C = ml.ml_mtimes(A, ml.ml_rdivide(1, B))
    else:
        ml.error('CHEBOP:MRDIVIDE:NotSupported', '%s/%s is not supported.', ml.class_(A), ml.class_(B))
    return C
