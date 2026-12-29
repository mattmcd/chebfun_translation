"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebop2/test_rhs2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebop2 = LazySymbol('chebfun_nd.translated.chebop2._class', 'chebop2')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_rhs2(pref: Any = _UNSET) -> Any:
    pass_ = ml.ml_empty()
    N = ml.ml_empty()
    tol = 1e-14
    op = ml.ml_anon((lambda u: ml.ml_dispatch('laplacian', u)), '@(u)laplacian(u)')
    N = chebop2(op)
    N = ml.ml_setfield(N, 'lbc', 0)
    N = ml.ml_setfield(N, 'rbc', 0)
    N = ml.ml_setfield(N, 'ubc', 0)
    N = ml.ml_setfield(N, 'dbc', 0)
    exact = ml.ml_mldivide(N, 1)
    op = ml.ml_anon((lambda u: ml.ml_sub(ml.ml_dispatch('laplacian', u), 1)), '@(u)laplacian(u)-1')
    N = chebop2(op)
    N = ml.ml_setfield(N, 'lbc', 0)
    N = ml.ml_setfield(N, 'rbc', 0)
    N = ml.ml_setfield(N, 'ubc', 0)
    N = ml.ml_setfield(N, 'dbc', 0)
    u = ml.ml_mldivide(N, 0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact)), tol), 1)
    N = chebop2(ml.ml_anon((lambda x, y, u: ml.ml_dispatch('laplacian', u)), '@(x,y,u)laplacian(u)'))
    N = ml.ml_setfield(N, 'lbc', 0)
    N = ml.ml_setfield(N, 'rbc', 0)
    N = ml.ml_setfield(N, 'ubc', 0)
    N = ml.ml_setfield(N, 'dbc', 0)
    x = chebfun2(ml.ml_anon((lambda x, y: x), '@(x,y)x'))
    exact = ml.ml_mldivide(N, ml.sin(x))
    op = ml.ml_anon((lambda x, y, u: ml.ml_sub(ml.ml_dispatch('laplacian', u), ml.sin(x))), '@(x,y,u)laplacian(u)-sin(x)')
    N = chebop2(op)
    N = ml.ml_setfield(N, 'lbc', 0)
    N = ml.ml_setfield(N, 'rbc', 0)
    N = ml.ml_setfield(N, 'ubc', 0)
    N = ml.ml_setfield(N, 'dbc', 0)
    u = ml.ml_mldivide(N, 0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact)), tol), 2)
    N = chebop2(ml.ml_anon((lambda x, y, u: ml.ml_sub(ml.ml_add(ml.ml_dispatch('laplacian', u), ml.sin(ml.ml_times(x, ml.ml_add(y, 0.1)))), 1)), '@(x,y,u)laplacian(u)+sin(x.*(y+.1))-1'))
    N = ml.ml_setfield(N, 'lbc', 0)
    N = ml.ml_setfield(N, 'rbc', 0)
    N = ml.ml_setfield(N, 'ubc', 0)
    N = ml.ml_setfield(N, 'dbc', 0)
    x = chebfun2(ml.ml_anon((lambda x, y: x), '@(x,y)x'))
    exact = ml.ml_mldivide(N, 0)
    op = ml.ml_anon((lambda x, y, u: ml.ml_add(ml.ml_dispatch('laplacian', u), ml.sin(ml.ml_times(x, ml.ml_add(y, 0.1))))), '@(x,y,u)laplacian(u)+sin(x.*(y+.1))')
    N = chebop2(op)
    N = ml.ml_setfield(N, 'lbc', 0)
    N = ml.ml_setfield(N, 'rbc', 0)
    N = ml.ml_setfield(N, 'ubc', 0)
    N = ml.ml_setfield(N, 'dbc', 0)
    u = ml.ml_mldivide(N, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(u, exact)), tol), 3)
    return pass_
