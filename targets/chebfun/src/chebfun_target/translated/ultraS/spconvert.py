"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@ultraS/spconvert.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def spconvert(n: Any = _UNSET, lam: Any = _UNSET) -> Any:
    T = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(lam, 0)):
        dg = ml.ml_mtimes(0.5, ml.ones(ml.ml_sub(n, 2), 1))
        T = ml.spdiags(ml.ml_vertcat(ml.ml_horzcat(1, 0), ml.ml_horzcat(0.5, 0), ml.ml_horzcat(dg, ml.ml_neg(dg))), ml.ml_horzcat(0, 2), n, n)
    else:
        dg = ml.ml_rdivide(lam, ml.ml_ctranspose(ml.ml_add(lam, ml.ml_colon(2, ml.ml_sub(n, 1)))))
        T = ml.spdiags(ml.ml_vertcat(ml.ml_horzcat(1, 0), ml.ml_horzcat(ml.ml_rdivide(lam, ml.ml_add(lam, 1)), 0), ml.ml_horzcat(dg, ml.ml_neg(dg))), ml.ml_horzcat(0, 2), n, n)
    return T
