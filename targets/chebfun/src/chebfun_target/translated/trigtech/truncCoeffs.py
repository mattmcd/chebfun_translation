"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@trigtech/truncCoeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def truncCoeffs(f: Any = _UNSET, n: Any = _UNSET) -> Any:
    c = ml.ml_empty()
    c = ml.ml_getfield(f, 'coeffs')
    N = ml.length(c)
    if ml.ml_bool(ml.ml_le(N, ml.ml_add(ml.ml_mtimes(2, n), 1))):
        return c
    if ml.ml_bool(ml.ml_eq(ml.rem(N, 2), 1)):
        k = ml.ml_mrdivide(ml.ml_add(N, 1), 2)
    else:
        k = ml.ml_add(ml.ml_mrdivide(N, 2), 1)
    c = ml.ml_vertcat(ml.ml_get(c, ml.ml_colon(ml.ml_sub(k, n), ml.ml_sub(k, 1))), ml.ml_get(c, ml.ml_colon(k, ml.ml_add(k, n))))
    return c
