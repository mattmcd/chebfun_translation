"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/chebpolyvalm.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def chebpolyvalm(p: Any = _UNSET, A: Any = _UNSET) -> Any:
    if p is not _UNSET:
        p = ml.ml_copy(p)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.size, A)
    n = _out_0
    m = _out_1
    if ml.ml_bool(ml.ml_ne(n, m)):
        ml.error('CHEBFUN:chebpolyvalm:square', 'Matrix must be square')
    if ml.ml_bool(ml.ml_not(ml.isvector(p))):
        ml.error('CHEBFUN:chebpolyvalm:vector', 'P must be a vector.')
    p = ml.flipud(ml.ml_get(p, ml.ML_COLON))
    p = ml.ml_set_cow(p, ml.ml_mtimes(2, ml.ml_get(p, 1)), 1)
    n = ml.length(p)
    BOld = ml.zeros(m)
    B = ml.zeros(m)
    BNew = B
    I = ml.eye(m)
    for k in ml.ml_iter(ml.ml_colon(n, 1, ml.ml_neg(1))):
        BOld = B
        B = BNew
        BNew = ml.ml_sub(ml.ml_add(ml.ml_mtimes(ml.ml_get(p, k), I), ml.ml_mtimes(ml.ml_mtimes(2, A), B)), BOld)
    p = ml.ml_mtimes(0.5, ml.ml_sub(BNew, BOld))
    return p
