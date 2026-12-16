"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebtech1/test_vals2coeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_vals2coeffs(*_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    pass_ = ml.ml_empty()
    tmp = ml.ml_empty()
    tol = ml.ml_mtimes(100, ml.eps)
    v = ml.sqrt(2)
    c = chebtech1.vals2coeffs(v)
    pass_ = ml.ml_set(pass_, ml.ml_eq(v, c), 1)
    v = ml.ml_transpose(ml.ml_colon(1, 6))
    cTrue = ml.ml_vertcat(ml.ml_mrdivide(7, 2), ml.ml_add(ml.ml_mrdivide(ml.sqrt(6), 2), ml.ml_mrdivide(ml.ml_mtimes(5, ml.sqrt(2)), 6)), 0, ml.ml_mrdivide(ml.sqrt(2), 6), 0, ml.ml_sub(ml.ml_mrdivide(ml.sqrt(6), 2), ml.ml_mrdivide(ml.ml_mtimes(5, ml.sqrt(2)), 6)))
    c = chebtech1.vals2coeffs(v)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(c, cTrue), ml.inf), tol), 2)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.any(ml.imag(c))), 3)
    c = chebtech1.vals2coeffs(ml.ml_mtimes(1j, v))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(c, ml.ml_mtimes(1j, cTrue)), ml.inf), tol), 4)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.any(ml.real(c))), 5)
    c = chebtech1.vals2coeffs(ml.ml_mtimes(ml.ml_add(1, 1j), v))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(c, ml.ml_mtimes(ml.ml_add(1, 1j), cTrue)), ml.inf), tol), 6)
    c = chebtech1.vals2coeffs(ml.ml_horzcat(v, ml.ml_get(v, ml.ml_colon(ml.ml_end(v, 0, 1), 1, ml.ml_neg(1)))))
    tmp = ml.ones(ml.size(cTrue))
    tmp = ml.ml_set(tmp, ml.ml_neg(1), ml.ml_colon(2, ml.ml_end(tmp, 0, 1), 2))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(c, ml.ML_COLON, 1), cTrue), ml.inf), tol)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(c, ml.ML_COLON, 2), ml.ml_times(tmp, cTrue)), ml.inf), tol))), 7)
    v = ml.ml_transpose(ml.ml_colon(1, 5))
    cTrue = ml.ml_vertcat(3, ml.ml_mtimes(ml.ml_mrdivide(2, 5), ml.ml_add(ml.sqrt(ml.ml_mrdivide(ml.ml_sub(5, ml.sqrt(5)), 2)), ml.ml_mtimes(2, ml.sqrt(ml.ml_mrdivide(ml.ml_add(5, ml.sqrt(5)), 2))))), 0, ml.ml_mtimes(ml.ml_mrdivide(2, 5), ml.ml_sub(ml.ml_mtimes(2, ml.sqrt(ml.ml_mrdivide(ml.ml_sub(5, ml.sqrt(5)), 2))), ml.sqrt(ml.ml_mrdivide(ml.ml_add(5, ml.sqrt(5)), 2)))), 0)
    c = chebtech1.vals2coeffs(v)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(c, cTrue), ml.inf), tol), 8)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.any(ml.imag(c))), 9)
    c = chebtech1.vals2coeffs(ml.ml_mtimes(1j, v))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(c, ml.ml_mtimes(1j, cTrue)), ml.inf), tol), 10)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.any(ml.real(c))), 11)
    c = chebtech1.vals2coeffs(ml.ml_mtimes(ml.ml_add(1, 1j), v))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(c, ml.ml_mtimes(ml.ml_add(1, 1j), cTrue)), ml.inf), tol), 12)
    c = chebtech1.vals2coeffs(ml.ml_horzcat(v, ml.ml_get(v, ml.ml_colon(ml.ml_end(v, 0, 1), 1, ml.ml_neg(1)))))
    tmp = ml.ones(ml.size(cTrue))
    tmp = ml.ml_set(tmp, ml.ml_neg(1), ml.ml_colon(ml.ml_sub(ml.ml_end(tmp, 0, 1), 1), 1, ml.ml_neg(2)))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(c, ml.ML_COLON, 1), cTrue), ml.inf), tol)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(c, ml.ML_COLON, 2), ml.ml_times(tmp, cTrue)), ml.inf), tol))), 13)
    v = ml.kron(ml.ml_vertcat(ml.ml_horzcat(1, ml.ml_neg(1)), ml.ml_horzcat(1, 1)), ml.ones(10, 1))
    c = chebtech1.vals2coeffs(v)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_get(c, ml.ml_colon(2, ml.ml_end(c, 0, 2), 2), 1), ml.inf), 0)) and ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_get(c, ml.ml_colon(1, ml.ml_end(c, 0, 2), 2), 2), ml.inf), 0))), 14)
    return pass_
