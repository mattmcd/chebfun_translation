"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebtech1/test_alias.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech = LazySymbol('chebfun_target.translated.chebtech._class', 'chebtech')
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_alias(*_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(2e2, ml.eps)
    c0 = ml.ml_ctranspose(ml.ml_colon(10, 1, ml.ml_neg(1)))
    c1 = chebtech1.alias(c0, 11)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_vertcat(c0, 0), c1), ml.inf), 0), 1)
    c2 = chebtech1.alias(c0, 9)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_ctranspose(ml.ml_colon(10, 2, ml.ml_neg(1))), c2), ml.inf), 0), 2)
    c3 = chebtech1.alias(c0, 3)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_ctranspose(ml.ml_horzcat(6, 1, 0)), c3), ml.inf), 0), 3)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(chebtech1.vals2coeffs(chebtech.clenshaw(chebtech1.chebpts(9), c0)), c2), ml.inf), tol), 4)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(chebtech1.vals2coeffs(chebtech.clenshaw(chebtech1.chebpts(3), c0)), c3), ml.inf), tol), 5)
    cc = ml.ml_horzcat(c0, ml.ml_get(c0, ml.ml_colon(ml.ml_end(c0, 0, 1), 1, ml.ml_neg(1))))
    c1 = chebtech1.alias(cc, 11)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_vertcat(cc, ml.ml_horzcat(0, 0)), c1), ml.inf), 0), 6)
    c2 = chebtech1.alias(cc, 9)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_ctranspose(ml.ml_vertcat(ml.ml_colon(10, 2, ml.ml_neg(1)), ml.ml_colon(1, 9))), c2), ml.inf), 0), 7)
    c3 = chebtech1.alias(cc, 3)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_ctranspose(ml.ml_vertcat(ml.ml_horzcat(6, 1, 0), ml.ml_horzcat(ml.ml_neg(6), ml.ml_neg(12), ml.ml_neg(11)))), c3), ml.inf), 0), 8)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(chebtech1.vals2coeffs(chebtech.clenshaw(chebtech1.chebpts(9), cc)), c2), ml.inf), tol), 9)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(chebtech1.vals2coeffs(chebtech.clenshaw(chebtech1.chebpts(3), cc)), c3), ml.inf), tol), 10)
    c0 = ml.ml_rdivide(1, ml.ml_power(ml.ml_colon(1000, 1, ml.ml_neg(1)), ml.ml_transpose(5)))
    n = 17
    c1 = chebtech1.alias(c0, n)
    v0 = chebtech1.coeffs2vals(c0)
    v2 = chebtech1.bary(chebtech1.chebpts(n), v0)
    c2 = chebtech1.vals2coeffs(v2)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(c1, c2), ml.inf), ml.ml_mtimes(n, tol)), 11)
    return pass_
