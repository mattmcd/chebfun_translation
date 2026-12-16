"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/trigtech/test_coeffs2vals.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_coeffs2vals(*_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(100, ml.eps)
    c = ml.sqrt(2)
    v = trigtech.coeffs2vals(c)
    pass_ = ml.ml_set(pass_, ml.ml_eq(c, v), 1)
    c = ml.ml_transpose(ml.ml_horzcat(0, 0.5, 0, 1, 0, 0.5))
    f_exact = (lambda x: ml.ml_add(1, ml.cos(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x))))
    x_pts = trigtech.trigpts(ml.numel(c))
    vTrue = ml.ml_get(f_exact, x_pts)
    v = trigtech.coeffs2vals(c)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(v, vTrue), ml.inf), tol), 2)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.any(ml.imag(v))), 3)
    v = trigtech.coeffs2vals(ml.ml_mtimes(1j, c))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(v, ml.ml_mtimes(1j, vTrue)), ml.inf), tol), 4)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.any(ml.real(v))), 5)
    v = trigtech.coeffs2vals(ml.ml_mtimes(ml.ml_add(1, 1j), c))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(v, ml.ml_mtimes(ml.ml_add(1, 1j), vTrue)), ml.inf), tol), 6)
    v = trigtech.coeffs2vals(ml.ml_horzcat(c, ml.ml_neg(c)))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(v, ml.ML_COLON, 1), vTrue), ml.inf), tol)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_add(ml.ml_get(v, ml.ML_COLON, 2), vTrue), ml.inf), tol))), 7)
    c = ml.ml_transpose(ml.ml_horzcat(0.5, 0.5j, 0, 1, 0, ml.ml_neg(0.5j), 0.5))
    f_exact = (lambda x: ml.ml_add(ml.ml_add(1, ml.sin(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x))), ml.cos(ml.ml_mtimes(ml.ml_mtimes(3, ml.pi), x))))
    x_pts = trigtech.trigpts(ml.numel(c))
    vTrue = ml.ml_get(f_exact, x_pts)
    v = trigtech.coeffs2vals(c)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(v, vTrue), ml.inf), tol), 8)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.any(ml.imag(v))), 9)
    v = trigtech.coeffs2vals(ml.ml_mtimes(1j, c))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(v, ml.ml_mtimes(1j, vTrue)), ml.inf), tol), 10)
    pass_ = ml.ml_set(pass_, ml.ml_not(ml.any(ml.real(v))), 11)
    v = trigtech.coeffs2vals(ml.ml_mtimes(ml.ml_add(1, 1j), c))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(v, ml.ml_mtimes(ml.ml_add(1, 1j), vTrue)), ml.inf), tol), 12)
    v = trigtech.coeffs2vals(ml.ml_horzcat(c, ml.ml_neg(c)))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(v, ml.ML_COLON, 1), vTrue), ml.inf), tol)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_add(ml.ml_get(v, ml.ML_COLON, 2), vTrue), ml.inf), tol))), 13)
    c = ml.ones(100, 1)
    v = trigtech.coeffs2vals(c)
    v = ml.ml_vertcat(v, ml.ml_get(v, 1))
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(v, ml.flipud(ml.conj(v)))), 0), 14)
    v = trigtech.coeffs2vals(ml.ml_mtimes(1j, c))
    v = ml.ml_vertcat(v, ml.ml_get(v, 1))
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_add(v, ml.flipud(ml.conj(v)))), 0), 15)
    return pass_
