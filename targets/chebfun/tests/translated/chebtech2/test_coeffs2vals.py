"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebtech2/test_coeffs2vals.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebtech1 = LazySymbol('chebfun_target.translated.chebtech1._class', 'chebtech1')
chebtech2 = LazySymbol('chebfun_target.translated.chebtech2._class', 'chebtech2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_coeffs2vals(*_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    pass_ = ml.ml_empty()
    tmp = ml.ml_empty()
    tol = ml.ml_mtimes(100, ml.eps)
    c = ml.sqrt(2)
    v = chebtech2.coeffs2vals(c)
    pass_ = ml.ml_set(pass_, ml.ml_eq(c, v), 1)
    c = ml.ml_transpose(ml.ml_colon(1, 5))
    vTrue = ml.ml_vertcat(3, ml.ml_add(ml.ml_neg(4), ml.sqrt(2)), 3, ml.ml_sub(ml.ml_neg(4), ml.sqrt(2)), 15)
    v = chebtech2.coeffs2vals(c)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(v, vTrue), ml.inf), tol), 2)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.any(ml.imag(v))), 3)
    v = chebtech2.coeffs2vals(ml.ml_mtimes(1j, c))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(v, ml.ml_mtimes(1j, vTrue)), ml.inf), tol), 4)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.any(ml.real(v))), 5)
    v = chebtech2.coeffs2vals(ml.ml_mtimes(ml.ml_add(1, 1j), c))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(v, ml.ml_mtimes(ml.ml_add(1, 1j), vTrue)), ml.inf), tol), 6)
    v = chebtech2.coeffs2vals(ml.ml_horzcat(c, ml.ml_get(c, ml.ml_colon(ml.ml_end(c, 0, 1), 1, ml.ml_neg(1)))))
    tmp = ml.ones(ml.size(vTrue))
    tmp = ml.ml_set(tmp, ml.ml_neg(1), ml.ml_colon(ml.ml_sub(ml.ml_end(tmp, 0, 1), 1), 1, ml.ml_neg(2)))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(v, ml.ML_COLON, 1), vTrue), ml.inf), tol)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(v, ml.ML_COLON, 2), ml.ml_times(tmp, vTrue)), ml.inf), tol))), 7)
    c = ml.kron(ml.ones(10, 1), ml.eye(2))
    v = chebtech1.coeffs2vals(c)
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_get(v, ml.ML_COLON, 1), ml.flipud(ml.ml_get(v, ml.ML_COLON, 1))), ml.inf), 0)) and ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_add(ml.ml_get(v, ml.ML_COLON, 2), ml.flipud(ml.ml_get(v, ml.ML_COLON, 2))), ml.inf), 0))), 8)
    return pass_
