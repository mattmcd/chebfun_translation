"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/trigtech/test_alias.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_target.translated._lazy import LazySymbol
trigtech = LazySymbol('chebfun_target.translated.trigtech._class', 'trigtech')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_alias(*_varargin: Any) -> Any:
    varargin = [list(_varargin)] if _varargin else []
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(10, ml.eps)
    c0 = ml.ml_ctranspose(ml.ml_colon(1, 9))
    c1 = trigtech.alias(c0, 13)
    pass_ = ml.ml_set(pass_, ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_vertcat(0, 0, c0, 0, 0), c1), ml.inf), 0), 1)
    n = ml.ml_horzcat(1, 2, 3, 7, 10, 12, 15)
    start = 1
    for j in ml.ml_iter(ml.ml_colon(1, ml.numel(n))):
        pass_ = ml.ml_set(pass_, test_alias_by_interpolating((lambda x: ml.cos(ml.ml_add(1, ml.sin(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x))))), ml.ml_get(n, j), tol), ml.ml_add(start, j))
    n = ml.ml_horzcat(1, 2, 3, 7, 10, 12, 15)
    start = ml.length(pass_)
    for j in ml.ml_iter(ml.ml_colon(1, ml.numel(n))):
        pass_ = ml.ml_set(pass_, test_alias_by_interpolating((lambda x: ml.ml_add(ml.cos(ml.ml_add(1, ml.sin(ml.ml_mtimes(ml.pi, x)))), ml.ml_mtimes(1j, ml.exp(ml.cos(ml.ml_mtimes(ml.pi, x)))))), ml.ml_get(n, j), tol), ml.ml_add(start, j))
    n = ml.ml_horzcat(8, 15)
    start = ml.length(pass_)
    for j in ml.ml_iter(ml.ml_colon(1, ml.numel(n))):
        pass_ = ml.ml_set(pass_, test_alias_by_interpolating((lambda x: ml.ml_add(1, ml.cos(ml.ml_mtimes(ml.ml_mtimes(3, ml.pi), x)))), ml.ml_get(n, j), tol), ml.ml_add(start, j))
    n = ml.ml_horzcat(8, 15)
    start = ml.length(pass_)
    for j in ml.ml_iter(ml.ml_colon(1, ml.numel(n))):
        pass_ = ml.ml_set(pass_, test_alias_by_interpolating((lambda x: ml.ml_add(ml.ml_add(1, ml.cos(ml.ml_mtimes(ml.ml_mtimes(3, ml.pi), x))), ml.ml_mtimes(1j, ml.sin(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x))))), ml.ml_get(n, j), tol), ml.ml_add(start, j))
    start = ml.length(pass_)
    n = ml.ml_horzcat(1, 2, 3, 7, 10, 12, 15)
    for j in ml.ml_iter(ml.ml_colon(1, ml.numel(n))):
        pass_ = ml.ml_set(pass_, test_alias_by_interpolating((lambda x: ml.ml_horzcat(ml.cos(ml.ml_mtimes(ml.pi, x)), ml.sin(ml.ml_add(1, ml.cos(ml.ml_mtimes(ml.pi, x)))), ml.exp(ml.cos(ml.ml_mtimes(ml.pi, x))))), ml.ml_get(n, j), tol), ml.ml_add(start, j))
    return pass_

def test_alias_by_interpolating(op: Any = _UNSET, n: Any = _UNSET, tol: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    f = trigtech.make(op)
    c = f.alias(ml.ml_getfield(f, 'coeffs'), n)
    x = trigtech.trigpts(ml.size(c, 1))
    cexact = f.vals2coeffs(ml.ml_get(op, x))
    pass_ = ml.ml_lt(ml.norm(ml.ml_sub(c, cexact), ml.inf), tol)
    return pass_
