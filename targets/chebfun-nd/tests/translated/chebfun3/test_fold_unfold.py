"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3/test_fold_unfold.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3 = LazySymbol('chebfun_nd.translated.chebfun3._class', 'chebfun3')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_fold_unfold() -> Any:
    pass_ = ml.ml_empty()
    m = 5
    n = 4
    p = 6
    T = ml.rand(m, n, p)
    M1 = chebfun3.unfold(T, 1)
    pass_ = ml.ml_set_cow(pass_, ml.all(ml.ml_eq(ml.size(M1), ml.ml_horzcat(m, ml.ml_mtimes(n, p)))), 1)
    T_new = chebfun3.fold(M1, ml.ml_horzcat(m, n, p), 1, ml.ml_horzcat(2, 3))
    err = ml.ml_sub(T_new, T)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.norm(ml.ml_get(err, ml.ML_COLON)), 0), 2)
    M2 = chebfun3.unfold(T, 2)
    pass_ = ml.ml_set_cow(pass_, ml.all(ml.ml_eq(ml.size(M2), ml.ml_horzcat(n, ml.ml_mtimes(m, p)))), 3)
    T_new = chebfun3.fold(M2, ml.ml_horzcat(m, n, p), 2, ml.ml_horzcat(1, 3))
    err = ml.ml_sub(T_new, T)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.norm(ml.ml_get(err, ml.ML_COLON)), 0), 4)
    M3 = chebfun3.unfold(T, 3)
    pass_ = ml.ml_set_cow(pass_, ml.all(ml.ml_eq(ml.size(M3), ml.ml_horzcat(p, ml.ml_mtimes(m, n)))), 5)
    T_new = chebfun3.fold(M3, ml.ml_horzcat(m, n, p), 3, ml.ml_horzcat(1, 2))
    err = ml.ml_sub(T_new, T)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.norm(ml.ml_get(err, ml.ML_COLON)), 0), 6)
    return pass_
