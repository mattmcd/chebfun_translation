"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spherefunv/test_feval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')
spherefunv = LazySymbol('chebfun_nd.translated.spherefunv._class', 'spherefunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_feval() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    ml.rng(9)
    f = ml.ml_anon((lambda x, y, z: ml.ml_add(ml.sin(ml.ml_add(x, ml.ml_times(y, z))), 1)), '@(x,y,z)sin(x+y.*z)+1')
    g = ml.ml_anon((lambda x, y, z: ml.ml_add(ml.cos(ml.ml_add(x, ml.ml_times(y, z))), 1)), '@(x,y,z)cos(x+y.*z)+1')
    h = ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_times(z, ml.ml_add(x, ml.ml_times(y, z))), 1)), '@(x,y,z)z.*(x+y.*z)+1')
    u = spherefunv(f, g, h)
    uexact = (lambda f=f, g=g, h=h: ml.ml_anon((lambda x, y, z: ml.ml_horzcat(ml.ml_get(f, x, y, z), ml.ml_get(g, x, y, z), ml.ml_get(h, x, y, z))), '@(x,y,z)[f(x,y,z)g(x,y,z)h(x,y,z)]'))()
    x = ml.rand(1, 3)
    x = ml.ml_mrdivide(x, ml.sqrt(ml.sum(ml.ml_power(x, 2))))
    y = ml.ml_get(x, 1, 2)
    z = ml.ml_get(x, 1, 3)
    x = ml.ml_get(x, 1, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(u, x, y, z), ml.ml_ctranspose(ml.ml_get(uexact, x, y, z))), ml.inf), tol), 1)
    x = ml.rand(10, 3)
    nrm = ml.sqrt(ml.sum(ml.ml_power(x, 2), 2))
    y = ml.ml_rdivide(ml.ml_get(x, ml.ML_COLON, 2), nrm)
    z = ml.ml_rdivide(ml.ml_get(x, ml.ML_COLON, 3), nrm)
    x = ml.ml_rdivide(ml.ml_get(x, ml.ML_COLON, 1), nrm)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(u, x, y, z), ml.ml_ctranspose(ml.ml_get(uexact, x, y, z))), ml.inf), tol), 2)
    f = ml.ml_anon((lambda x, y, z: ml.ml_add(ml.sin(ml.ml_add(x, ml.ml_times(y, z))), 1)), '@(x,y,z)sin(x+y.*z)+1')
    g = ml.ml_anon((lambda x, y, z: ml.ml_add(ml.cos(ml.ml_add(x, ml.ml_times(y, z))), 1)), '@(x,y,z)cos(x+y.*z)+1')
    h = ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_times(z, ml.ml_add(x, ml.ml_times(y, z))), 1)), '@(x,y,z)z.*(x+y.*z)+1')
    u = spherefunv(f, g, h)
    f = redefine_function_handle(f)
    g = redefine_function_handle(g)
    h = redefine_function_handle(h)
    uexact = (lambda f=f, g=g, h=h: ml.ml_anon((lambda lam, th: ml.ml_horzcat(ml.ml_get(f, lam, th), ml.ml_get(g, lam, th), ml.ml_get(h, lam, th))), '@(lam,th)[f(lam,th)g(lam,th)h(lam,th)]'))()
    lambda_ = ml.rand()
    theta = ml.rand()
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(u, theta, lambda_), ml.ml_ctranspose(ml.ml_get(uexact, theta, lambda_))), ml.inf), tol), 3)
    lambda_ = ml.rand(10, 1)
    theta = ml.rand(10, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(u, theta, lambda_), ml.ml_ctranspose(ml.ml_get(uexact, theta, lambda_))), ml.inf), tol), 4)
    try:
        y = ml.ml_get(u, 1, 1, 1)
        pass_ = ml.ml_set_cow(pass_, ml.false, 5)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set_cow(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:SPHEREFUN:FEVAL:pointsNotOnSphere'), 5)
    return pass_

def redefine_function_handle(f: Any = _UNSET) -> Any:
    if ml.ml_bool(ml.ml_eq(ml.nargin(f), 3)):
        f = (lambda f=f: ml.ml_anon((lambda lam, th: spherefun.sphf2cartf(f, lam, th, 0)), '@(lam,th)spherefun.sphf2cartf(f,lam,th,0)'))()
    return f
