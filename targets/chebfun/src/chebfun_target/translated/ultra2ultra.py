"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/ultra2ultra.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
jac2jac = LazySymbol('chebfun_target.translated.jac2jac', 'jac2jac')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def ultra2ultra(c: Any = _UNSET, lam_in: Any = _UNSET, lam_out: Any = _UNSET) -> Any:
    n = ml.ml_sub(ml.length(c), 1)
    c = ml.ml_rdivide(c, scl(lam_in, n))
    c = jac2jac(c, ml.ml_sub(lam_in, 0.5), ml.ml_sub(lam_in, 0.5), ml.ml_sub(lam_out, 0.5), ml.ml_sub(lam_out, 0.5))
    c = ml.ml_times(c, scl(lam_out, n))
    return c

def scl(lam: Any = _UNSET, n: Any = _UNSET) -> Any:
    s = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(lam, 0)):
        nn = ml.ml_transpose(ml.ml_colon(0, ml.ml_sub(n, 1)))
        s = ml.ml_vertcat(1, ml.cumprod(ml.ml_rdivide(ml.ml_add(nn, 0.5), ml.ml_add(nn, 1))))
    else:
        nn = ml.ml_transpose(ml.ml_colon(0, n))
        s = ml.ml_mtimes(ml.ml_rdivide(ml.gamma(ml.ml_mtimes(2, lam)), ml.gamma(ml.ml_add(lam, 0.5))), ml.exp(ml.ml_sub(ml.gammaln(ml.ml_add(ml.ml_add(lam, 0.5), nn)), ml.gammaln(ml.ml_add(ml.ml_mtimes(2, lam), nn)))))
    return s
