"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun/test_spline.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_spline(pref: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    x = ml.ml_colon(0, 10)
    y = ml.sin(x)
    f = chebfun.spline(x, y)
    tol = ml.ml_mtimes(10, ml.eps)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(f, x), y)), tol), 1)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.numel(ml.ml_getfield(f, 'funs')), 10), 2)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(f), 40), 3)
    x = ml.ml_ctranspose(ml.ml_colon(0, 10))
    y = ml.ml_horzcat(ml.sin(x), ml.cos(x))
    f = chebfun.spline(x, y)
    tol = ml.ml_mtimes(10, ml.eps)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(f, x), y)), tol), 4)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.numel(ml.ml_getfield(f, 'funs')), 10), 5)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(f), 40), 6)
    x = ml.ml_ctranspose(ml.ml_colon(0, 10))
    y = ml.ml_horzcat(ml.sin(x), ml.cos(x))
    y = ml.ml_vertcat(ml.ml_horzcat(0, 0), y, ml.ml_horzcat(0, 0))
    f = chebfun.spline(x, y)
    tol = ml.ml_mtimes(10, ml.eps)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(f, x), ml.ml_get(y, ml.ml_colon(2, ml.ml_sub(ml.ml_end(y, 0, 2), 1)), ml.ML_COLON))), tol), 7)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.numel(ml.ml_getfield(f, 'funs')), 10), 8)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(f), 40), 9)
    pass_ = ml.ml_set(pass_, 1, 10)
    dom = ml.ml_horzcat(0.01, 10.01)
    x = ml.ml_ctranspose(ml.ml_colon(0, 10))
    y = ml.ml_horzcat(ml.sin(x), ml.cos(x))
    f = chebfun.spline(x, y, dom)
    tol = ml.ml_mtimes(10, ml.eps)
    pass_ = ml.ml_set(pass_, ml.all(ml.ml_eq(ml.ml_getfield(f, 'domain'), ml.ml_horzcat(ml.ml_get(dom, 1), ml.ml_colon(1, 10), ml.ml_get(dom, 2)))), 11)
    pass_ = ml.ml_set(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(f, ml.ml_get(x, ml.ml_colon(2, ml.ml_end(x, 0, 1)))), ml.ml_get(y, ml.ml_colon(2, ml.ml_end(y, 0, 2)), ml.ML_COLON))), tol), 12)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.numel(ml.ml_getfield(f, 'funs')), 11), 13)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.length(f), 44), 14)
    return pass_
