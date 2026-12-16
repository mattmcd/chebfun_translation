"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/trigtech/test_vals2coeffs.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
trigpts = LazySymbol('chebfun_target.translated.trigpts', 'trigpts')
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_vals2coeffs(*_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    pass_ = ml.ml_empty()
    vals = ml.ml_empty()
    tol = ml.ml_mtimes(100, ml.eps)
    vals = ml.sqrt(2)
    c = trigtech.vals2coeffs(vals)
    pass_ = ml.ml_set(pass_, ml.ml_eq(vals, c), 1)
    f_exact = (lambda x: ml.ml_add(1, ml.cos(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x))))
    x_pts = trigtech.trigpts(5)
    vals = ml.ml_get(f_exact, x_pts)
    cTrue = ml.ml_transpose(ml.ml_horzcat(0.5, 0, 1, 0, 0.5))
    c = trigtech.vals2coeffs(vals)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(c, cTrue), ml.inf), tol), 2)
    c = trigtech.vals2coeffs(ml.ml_mtimes(1j, vals))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(c, ml.ml_mtimes(1j, cTrue)), ml.inf), tol), 3)
    c = trigtech.vals2coeffs(ml.ml_mtimes(ml.ml_add(1, 1j), vals))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(c, ml.ml_mtimes(ml.ml_add(1, 1j), cTrue)), ml.inf), tol), 4)
    c = trigtech.vals2coeffs(ml.ml_horzcat(vals, ml.ml_neg(vals)))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(c, ml.ML_COLON, 1), cTrue), ml.inf), tol)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_add(ml.ml_get(c, ml.ML_COLON, 2), cTrue), ml.inf), tol))), 5)
    x_pts = trigtech.trigpts(6)
    f_exact = (lambda x: ml.ml_add(ml.ml_add(1, ml.sin(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x))), ml.cos(ml.ml_mtimes(ml.ml_mtimes(3, ml.pi), x))))
    vals = ml.ml_get(f_exact, x_pts)
    cTrue = ml.ml_transpose(ml.ml_horzcat(1, 0.5j, 0, 1, 0, ml.ml_neg(0.5j)))
    c = trigtech.vals2coeffs(vals)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(c, cTrue), ml.inf), tol), 6)
    c = trigtech.vals2coeffs(ml.ml_mtimes(1j, vals))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(c, ml.ml_mtimes(1j, cTrue)), ml.inf), tol), 7)
    c = trigtech.vals2coeffs(ml.ml_mtimes(ml.ml_add(1, 1j), vals))
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(c, ml.ml_mtimes(ml.ml_add(1, 1j), cTrue)), ml.inf), tol), 8)
    c = trigtech.vals2coeffs(ml.ml_horzcat(vals, ml.ml_neg(vals)))
    pass_ = ml.ml_set(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(c, ml.ML_COLON, 1), cTrue), ml.inf), tol)) and ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_add(ml.ml_get(c, ml.ML_COLON, 2), cTrue), ml.inf), tol))), 9)
    x = trigpts(123)
    vals = ml.ml_horzcat(ml.cos(ml.ml_mtimes(ml.pi, x)), ml.sin(ml.ml_mtimes(ml.pi, x)), ml.ml_add(ml.cos(ml.ml_mtimes(ml.pi, x)), ml.sin(ml.ml_mtimes(ml.pi, x))))
    vals = ml.ml_set(vals, 0, 1, 2)
    c = trigtech.vals2coeffs(vals)
    pass_ = ml.ml_set(pass_, (ml.ml_bool((ml.ml_bool((ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_get(c, ml.ML_COLON, 1), ml.flipud(ml.ml_get(c, ml.ML_COLON, 1))), ml.inf), 0)) and ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_add(ml.ml_get(c, ml.ML_COLON, 2), ml.flipud(ml.ml_get(c, ml.ML_COLON, 2))), ml.inf), 0)))) and ml.ml_bool(ml.ml_gt(ml.norm(ml.ml_sub(ml.ml_get(c, ml.ML_COLON, 3), ml.flipud(ml.ml_get(c, ml.ML_COLON, 3))), ml.inf), 0)))) and ml.ml_bool(ml.ml_gt(ml.norm(ml.ml_add(ml.ml_get(c, ml.ML_COLON, 3), ml.flipud(ml.ml_get(c, ml.ML_COLON, 3))), ml.inf), 0))), 10)
    return pass_
