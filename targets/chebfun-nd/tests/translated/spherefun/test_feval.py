"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spherefun/test_feval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_feval() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    ml.rng(9)
    f = ml.ml_anon((lambda x, y, z: ml.ml_add(ml.sin(ml.ml_add(x, ml.ml_times(y, z))), 1)), '@(x,y,z)sin(x+y.*z)+1')
    f = redefine_function_handle(f)
    g = spherefun(f)
    lambda_ = ml.rand()
    theta = ml.rand()
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(g, theta, lambda_), ml.ml_get(f, theta, lambda_))), tol), 1)
    lambda_ = ml.rand(10, 1)
    theta = ml.rand(10, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(g, theta, lambda_), ml.ml_get(f, theta, lambda_)), ml.inf), tol), 2)
    lambda_ = ml.rand(1, 10)
    theta = ml.rand(1, 10)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(g, theta, lambda_), ml.ml_get(f, theta, lambda_))), tol), 3)
    lambda_ = ml.rand(2, 10)
    theta = ml.rand(2, 10)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(g, theta, lambda_), ml.ml_get(f, theta, lambda_)), ml.inf), tol), 4)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, ml.rand(3, 1))
    lambda_ = _out_0
    theta = _out_1
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(g, theta, lambda_), ml.ml_get(f, theta, lambda_)), ml.inf), tol), 5)
    f = ml.ml_anon((lambda x, y, z: ml.ml_add(ml.sin(ml.ml_add(x, ml.ml_times(y, z))), 1)), '@(x,y,z)sin(x+y.*z)+1')
    x = ml.rand(1, 3)
    x = ml.ml_mrdivide(x, ml.sqrt(ml.sum(ml.ml_power(x, 2))))
    y = ml.ml_get(x, 1, 2)
    z = ml.ml_get(x, 1, 3)
    x = ml.ml_get(x, 1, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(g, x, y, z), ml.ml_get(f, x, y, z)), ml.inf), tol), 6)
    x = ml.rand(10, 3)
    nrm = ml.sqrt(ml.sum(ml.ml_power(x, 2), 2))
    y = ml.ml_rdivide(ml.ml_get(x, ml.ML_COLON, 2), nrm)
    z = ml.ml_rdivide(ml.ml_get(x, ml.ML_COLON, 3), nrm)
    x = ml.ml_rdivide(ml.ml_get(x, ml.ML_COLON, 1), nrm)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(g, x, y, z), ml.ml_get(f, x, y, z)), ml.inf), tol), 7)
    x = ml.rand(10, 3)
    y = ml.rand(10, 3)
    z = ml.rand(10, 3)
    nrm = ml.sqrt(ml.ml_add(ml.ml_add(ml.ml_power(x, 2), ml.ml_power(y, 2)), ml.ml_power(z, 2)))
    y = ml.ml_rdivide(y, nrm)
    z = ml.ml_rdivide(z, nrm)
    x = ml.ml_rdivide(x, nrm)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(g, x, y, z), ml.ml_get(f, x, y, z)), ml.inf), tol), 8)
    try:
        y = ml.ml_get(g, 1, 1, 1)
        pass_ = ml.ml_set_cow(pass_, ml.false, 9)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set_cow(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:SPHEREFUN:FEVAL:pointsNotOnSphere'), 9)
    return pass_

def redefine_function_handle(f: Any = _UNSET) -> Any:
    if ml.ml_bool(ml.ml_eq(ml.nargin(f), 3)):
        f = (lambda f=f: ml.ml_anon((lambda lam, th: spherefun.sphf2cartf(f, lam, th, 0)), '@(lam,th)spherefun.sphf2cartf(f,lam,th,0)'))()
    return f
