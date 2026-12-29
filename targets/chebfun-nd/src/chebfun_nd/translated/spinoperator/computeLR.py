"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/@spinoperator/computeLR.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def computeLR(S: Any = _UNSET, dt: Any = _UNSET, L: Any = _UNSET, M: Any = _UNSET) -> Any:
    LR = ml.ml_empty()
    dim = ml.ml_dispatch('getDimension', S)
    nVars = ml.ml_getfield(S, 'numVars')
    N = ml.ml_mrdivide(ml.size(L, 1), nVars)
    if ml.ml_bool(ml.ml_eq(ml.isreal(L), 1)):
        r = ml.exp(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(1j, ml.pi), ml.ml_sub(ml.ml_colon(1, M), 0.5)), M))
    else:
        r = ml.exp(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(2j, ml.pi), ml.ml_sub(ml.ml_colon(1, M), 0.5)), M))
    LR = ml.ml_add(ml.ml_mtimes(dt, ml.repmat(ml.ml_get(L, ml.ML_COLON), 1, M)), ml.repmat(r, ml.ml_mtimes(nVars, ml.ml_mpower(N, dim)), 1))
    return LR
