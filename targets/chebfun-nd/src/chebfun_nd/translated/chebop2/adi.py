"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@chebop2/adi.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def adi(A: Any = _UNSET, B: Any = _UNSET, F: Any = _UNSET, p: Any = _UNSET, q: Any = _UNSET) -> Any:
    X = ml.ml_empty()
    m = ml.size(A, 1)
    n = ml.size(B, 1)
    X = ml.zeros(m, n)
    Im = ml.speye(m)
    In = ml.speye(n)
    for j in ml.ml_iter(ml.ml_colon(1, ml.numel(p))):
        X = ml.ml_mrdivide(ml.ml_sub(F, ml.ml_mtimes(ml.ml_add(A, ml.ml_mtimes(ml.ml_get(q, j), Im)), X)), ml.ml_add(B, ml.ml_mtimes(ml.ml_get(q, j), In)))
        X = ml.ml_mldivide(ml.ml_add(A, ml.ml_mtimes(ml.ml_get(p, j), Im)), ml.ml_sub(F, ml.ml_mtimes(X, ml.ml_add(B, ml.ml_mtimes(ml.ml_get(p, j), In)))))
    return X
