"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebtech1/test_coeffs2vals.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_coeffs2vals(*_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(100, ml.eps)
    c = ml.sqrt(2)
    v = chebtech1.coeffs2vals(c)
    pass_ = ml.ml_set(pass_, ml.ml_eq(c, v), 1)
    c = ml.ml_transpose(ml.ml_colon(6, 1, ml.ml_neg(1)))
    vTrue = ml.ml_vertcat(ml.ml_add(ml.ml_add(ml.ml_sub(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_neg(3), ml.sqrt(6)), 2), ml.ml_mrdivide(5, ml.sqrt(2))), ml.ml_mtimes(2, ml.sqrt(3))), 7), ml.ml_sub(4, ml.ml_mrdivide(ml.sqrt(2), 2)), ml.ml_add(ml.ml_sub(ml.ml_add(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_neg(3), ml.sqrt(6)), 2), ml.ml_mrdivide(5, ml.sqrt(2))), ml.ml_mtimes(2, ml.sqrt(3))), 7), ml.ml_add(ml.ml_sub(ml.ml_sub(ml.ml_mrdivide(ml.ml_mtimes(3, ml.sqrt(6)), 2), ml.ml_mrdivide(5, ml.sqrt(2))), ml.ml_mtimes(2, ml.sqrt(3))), 7), ml.ml_add(4, ml.ml_mrdivide(ml.sqrt(2), 2)), ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_mrdivide(ml.ml_mtimes(3, ml.sqrt(6)), 2), ml.ml_mrdivide(5, ml.sqrt(2))), ml.ml_mtimes(2, ml.sqrt(3))), 7))
    v = chebtech1.coeffs2vals(c)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(v, vTrue), ml.inf), tol), 2)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.any(ml.imag(v))), 3)
    v = chebtech1.coeffs2vals(ml.ml_mtimes(1j, c))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(v, ml.ml_mtimes(1j, vTrue)), ml.inf), tol), 4)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.any(ml.real(v))), 5)
    v = chebtech1.coeffs2vals(ml.ml_mtimes(ml.ml_add(1, 1j), c))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(v, ml.ml_mtimes(ml.ml_add(1, 1j), vTrue)), ml.inf), tol), 6)
    v = chebtech1.coeffs2vals(ml.ml_horzcat(c, ml.ml_neg(c)))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(v, ml.ML_COLON, 1), vTrue), ml.inf), tol)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_add(ml.ml_get(v, ml.ML_COLON, 2), vTrue), ml.inf), tol))), 7)
    c = ml.ml_transpose(ml.ml_colon(5, 1, ml.ml_neg(1)))
    vTrue = ml.ml_vertcat(ml.ml_sub(ml.ml_sub(ml.ml_add(ml.ml_mrdivide(11, 2), ml.sqrt(5)), ml.ml_mtimes(2, ml.sqrt(ml.ml_mrdivide(ml.ml_add(5, ml.sqrt(5)), 2)))), ml.sqrt(ml.ml_mrdivide(ml.ml_sub(5, ml.sqrt(5)), 2))), ml.ml_add(ml.ml_sub(ml.ml_sub(ml.ml_mrdivide(11, 2), ml.sqrt(5)), ml.ml_mtimes(2, ml.sqrt(ml.ml_mrdivide(ml.ml_sub(5, ml.sqrt(5)), 2)))), ml.sqrt(ml.ml_mrdivide(ml.ml_add(5, ml.sqrt(5)), 2))), 3, ml.ml_sub(ml.ml_add(ml.ml_sub(ml.ml_mrdivide(11, 2), ml.sqrt(5)), ml.ml_mtimes(2, ml.sqrt(ml.ml_mrdivide(ml.ml_sub(5, ml.sqrt(5)), 2)))), ml.sqrt(ml.ml_mrdivide(ml.ml_add(5, ml.sqrt(5)), 2))), ml.ml_add(ml.ml_add(ml.ml_add(ml.ml_mrdivide(11, 2), ml.sqrt(5)), ml.ml_mtimes(2, ml.sqrt(ml.ml_mrdivide(ml.ml_add(5, ml.sqrt(5)), 2)))), ml.sqrt(ml.ml_mrdivide(ml.ml_sub(5, ml.sqrt(5)), 2))))
    v = chebtech1.coeffs2vals(c)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(v, vTrue), ml.inf), tol), 8)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.any(ml.imag(v))), 9)
    v = chebtech1.coeffs2vals(ml.ml_mtimes(1j, c))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(v, ml.ml_mtimes(1j, vTrue)), ml.inf), tol), 10)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.any(ml.real(v))), 11)
    v = chebtech1.coeffs2vals(ml.ml_mtimes(ml.ml_add(1, 1j), c))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(v, ml.ml_mtimes(ml.ml_add(1, 1j), vTrue)), ml.inf), tol), 12)
    v = chebtech1.coeffs2vals(ml.ml_horzcat(c, ml.ml_neg(c)))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(v, ml.ML_COLON, 1), vTrue), ml.inf), tol)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_add(ml.ml_get(v, ml.ML_COLON, 2), vTrue), ml.inf), tol))), 13)
    c = ml.kron(ml.ones(10, 1), ml.eye(2))
    v = chebtech1.coeffs2vals(c)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_get(v, ml.ML_COLON, 1), ml.flipud(ml.ml_get(v, ml.ML_COLON, 1))), ml.inf), 0)) and ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_add(ml.ml_get(v, ml.ML_COLON, 2), ml.flipud(ml.ml_get(v, ml.ML_COLON, 2))), ml.inf), 0))), 14)
    return pass_
