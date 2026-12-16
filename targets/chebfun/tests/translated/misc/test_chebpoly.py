"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/misc/test_chebpoly.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebpoly = LazySymbol('chebfun_target.translated.chebpoly', 'chebpoly')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_chebpoly(pref: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    tol = 1e-14
    n = ml.ml_horzcat(0, 1, 2, 3, 5, 8)
    x = ml.ml_ctranspose(ml.linspace(ml.ml_neg(1), 1, 10))
    x = ml.ml_get(x, ml.ml_horzcat(2, ml.ml_sub(ml.ml_end(x, 0, 1), 1)))
    T1 = chebpoly(n, 1)
    T1x = ml.feval(T1, x)
    T2 = ml.cos(ml.ml_mtimes(ml.acos(x), n))
    err = ml.ml_sub(T2, T1x)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), tol), 1)
    U1 = chebpoly(n, 2)
    U1x = ml.feval(U1, x)
    U2 = ml.ml_rdivide(ml.sin(ml.ml_mtimes(ml.acos(x), ml.ml_add(n, 1))), ml.sin(ml.ml_mtimes(ml.acos(x), ml.ml_add(1, ml.ml_mtimes(0, n)))))
    err = ml.ml_sub(U2, U1x)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_get(err, ml.ML_COLON), ml.inf), tol), 2)
    T = chebpoly(27)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.max(T), 1)), tol), 3)
    T = chebpoly(44)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_add(ml.min(T), 1)), tol), 4)
    T = chebpoly(ml.ml_array(ml.ml_colon(7, 8)))
    v = ml.ml_mtimes(T, ml.ml_vertcat(1, 1))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_get(v, ml.ml_neg(1))), tol), 5)
    T = chebpoly(1e5)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(T, 1), 1)), tol), 6)
    return pass_
