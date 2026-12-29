"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spherefun/test_coeffs2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_coeffs2() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    f = spherefun(ml.ml_anon((lambda lambda_, theta: ml.cos(theta)), '@(lambda,theta)cos(theta)'))
    c = ml.ml_ctranspose(ml.ml_horzcat(0.5, 0, 0.5))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('coeffs2', f), c)), tol), 1)
    f = spherefun(ml.ml_anon((lambda lambda_, theta: ml.ml_times(ml.sin(theta), ml.sin(lambda_))), '@(lambda,theta)sin(theta).*sin(lambda)'))
    c = ml.ml_mtimes(ml.ml_mrdivide(1, 4), ml.ml_vertcat(ml.ml_horzcat(ml.ml_neg(1), 0, 1), ml.ml_horzcat(0, 0, 0), ml.ml_horzcat(1, 0, ml.ml_neg(1))))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('coeffs2', f), c)), tol), 2)
    f = spherefun(ml.ml_anon((lambda lambda_, theta: ml.ml_add(ml.ml_times(ml.sin(theta), ml.sin(lambda_)), ml.cos(theta))), '@(lambda,theta)sin(theta).*sin(lambda)+cos(theta)'))
    c = ml.ml_mtimes(ml.ml_mrdivide(1, 4), ml.ml_vertcat(ml.ml_horzcat(ml.ml_neg(1), 2, 1), ml.ml_horzcat(0, 0, 0), ml.ml_horzcat(1, 2, ml.ml_neg(1))))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('coeffs2', f), c)), tol), 3)
    f = spherefun(ml.ml_anon((lambda lambda_, theta: ml.ml_add(ml.ml_times(ml.ml_times(ml.ml_power(ml.sin(theta), 2), ml.sin(lambda_)), ml.cos(lambda_)), ml.ml_power(ml.cos(theta), 2))), '@(lambda,theta)sin(theta).^2.*sin(lambda).*cos(lambda)+cos(theta).^2'))
    c = ml.ml_mtimes(ml.ml_mrdivide(1, 16), ml.ml_vertcat(ml.ml_horzcat(ml.ml_neg(1j), 0, 4, 0, 1j), ml.ml_horzcat(0, 0, 0, 0, 0), ml.ml_horzcat(2j, 0, 8, 0, ml.ml_neg(2j)), ml.ml_horzcat(0, 0, 0, 0, 0), ml.ml_horzcat(ml.ml_neg(1j), 0, 4, 0, 1j)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('coeffs2', f), c)), tol), 4)
    f = spherefun(ml.zeros(5, 4))
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.norm(ml.ml_sub(ml.ml_dispatch('coeffs2', f), ml.zeros(5, 4))), 0), 5)
    return pass_
