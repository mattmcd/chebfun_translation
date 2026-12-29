"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spherefun/test_constructor.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')
trigpts = LazySymbol('chebfun_target.translated.trigpts', 'trigpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_constructor() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(2e3, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    f = ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_add(ml.ml_power(x, 2), ml.ml_power(y, 2)), ml.ml_power(z, 2))), '@(x,y,z)x.^2+y.^2+z.^2')
    f = redefine_function_handle(f)
    g = spherefun(f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(SampleError(f, g), tol), 1)
    f = ml.ml_anon((lambda x, y, z: ml.exp(ml.ml_neg(ml.cos(ml.ml_mtimes(ml.pi, ml.ml_add(ml.ml_add(x, y), z)))))), '@(x,y,z)exp(-cos(pi*(x+y+z)))')
    f = redefine_function_handle(f)
    g = spherefun(f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(SampleError(f, g), tol), 2)
    f = ml.ml_anon((lambda x, y, z: ml.ml_sub(1, ml.exp(x))), '@(x,y,z)1-exp(x)')
    g = spherefun(f)
    f = redefine_function_handle(f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(SampleError(f, g), tol), 3)
    f = ml.ml_anon((lambda x, y, z: ml.exp(y)), '@(x,y,z)exp(y)')
    g = spherefun(f)
    f = redefine_function_handle(f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(SampleError(f, g), tol), 4)
    f = ml.ml_anon((lambda x, y, z: ml.exp(z)), '@(x,y,z)exp(z)')
    g = spherefun(f)
    f = redefine_function_handle(f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(SampleError(f, g), tol), 5)
    f = ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(x, y))), '@(x,y,z)cos(x.*y)')
    g = spherefun(f)
    f = redefine_function_handle(f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(SampleError(f, g), tol), 6)
    f = ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)sin(x.*y.*z)')
    g = spherefun(f)
    f = redefine_function_handle(f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(SampleError(f, g), tol), 7)
    f = ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_add(x, ml.ml_times(y, z)))), '@(x,y,z)sin(x+y.*z)')
    f = redefine_function_handle(f)
    g = spherefun(f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(SampleError(f, g), tol), 8)
    f = ml.ml_anon((lambda x, y, z: ml.ml_add(ml.sin(ml.ml_add(x, ml.ml_times(y, z))), 1)), '@(x,y,z)sin(x+y.*z)+1')
    f = redefine_function_handle(f)
    g = spherefun(f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(SampleError(f, g), tol), 9)
    f = ml.ml_anon((lambda x, y, z: ml.ml_mtimes(0, x)), '@(x,y,z)0*x')
    g = spherefun(f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.norm(g, ml.inf), 0), 10)
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.cos(z)), '@(x,y,z)cos(z)'))
    g = spherefun(ml.ml_anon((lambda x, y, z: ml.cos(z)), '@(x,y,z)cos(z)'), 'vectorize')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g)), tol), 11)
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(x, y), z)), '@(x,y,z)x.*y.*z'))
    g = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_mtimes(ml.ml_mtimes(x, y), z)), '@(x,y,z)x*y*z'), 'vectorize')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g)), tol), 12)
    f = spherefun(ml.ml_anon((lambda x, y, z: 1), '@(x,y,z)1'))
    g = spherefun(ml.ml_anon((lambda x, y, z: 1), '@(x,y,z)1'), 'vectorize')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g)), tol), 13)
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_add(1, ml.ml_times(x, ml.sin(ml.ml_times(x, y))))), '@(x,y,z)1+x.*sin(x.*y)'))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, f)
    m = _out_0
    n = _out_1
    F = ml.ml_dispatch('sample', f, ml.ml_add(m, ml.mod(m, 2)), n)
    g = spherefun(F)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g)), tol), 14)
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_add(1, ml.ml_mtimes(0, x))), '@(x,y,z)1+0*x'))
    F = ml.ones(2, 2)
    g = spherefun(F)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g)), tol), 15)
    F = ml.ones(1, 2)
    try:
        g = spherefun(F)
        pass_ = ml.ml_set_cow(pass_, ml.false, 16)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set_cow(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:SPHEREFUN:constructor:poleSamples'), 16)
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.exp(ml.ml_mtimes(ml.ml_neg(10), ml.ml_add(ml.ml_add(ml.ml_power(ml.ml_sub(x, ml.ml_mrdivide(1, ml.sqrt(2))), 2), ml.ml_power(ml.ml_sub(z, ml.ml_mrdivide(1, ml.sqrt(2))), 2)), ml.ml_power(y, 2))))), '@(x,y,z)exp(-10*((x-1/sqrt(2)).^2+(z-1/sqrt(2)).^2+y.^2))'))
    C = ml.ml_dispatch('coeffs2', f)
    g = spherefun(C, 'coeffs')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g)), tol), 17)
    ff = ml.ml_anon((lambda x, y, z: ml.exp(ml.ml_mtimes(ml.ml_neg(10), ml.ml_add(ml.ml_add(ml.ml_power(ml.ml_sub(x, ml.ml_mrdivide(1, ml.sqrt(2))), 2), ml.ml_power(ml.ml_sub(z, ml.ml_mrdivide(1, ml.sqrt(2))), 2)), ml.ml_power(y, 2))))), '@(x,y,z)exp(-10*((x-1/sqrt(2)).^2+(z-1/sqrt(2)).^2+y.^2))')
    f = spherefun(ff, 5)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.rank(f), 5), 18)
    f = spherefun(ff, 6)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.rank(f), 6), 19)
    f = spherefun(ff)
    g = spherefun(f, 7)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.rank(g), 7), 20)
    g = spherefun(f, 0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.rank(g), 0), 21)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(g), tol), 22)
    try:
        f = spherefun(ff, ml.ml_neg(1))
        pass_ = ml.ml_set_cow(pass_, ml.false, 23)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set_cow(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:SPHEREFUN:constructor:parseInputs:domain3'), 23)
    ff = ml.ml_anon((lambda x, y, z: ml.exp(ml.ml_mtimes(ml.ml_neg(10), ml.ml_add(ml.ml_add(ml.ml_power(ml.ml_sub(x, ml.ml_mrdivide(1, ml.sqrt(2))), 2), ml.ml_power(ml.ml_sub(z, ml.ml_mrdivide(1, ml.sqrt(2))), 2)), ml.ml_power(y, 2))))), '@(x,y,z)exp(-10*((x-1/sqrt(2)).^2+(z-1/sqrt(2)).^2+y.^2))')
    f = spherefun(ff)
    g = spherefun(ff, 'eps', 1e-5)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.rank(g), ml.rank(f)), 24)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, f)
    mf = _out_0
    nf = _out_1
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, g)
    mg = _out_0
    ng = _out_1
    pass_ = ml.ml_set_cow(pass_, (ml.ml_bool(ml.ml_lt(mg, mf)) and ml.ml_bool(ml.ml_lt(ng, nf))), 25)
    f = spherefun(1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.norm(ml.ml_sub(f, 1), ml.inf), 0), 26)
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.exp(ml.ml_mtimes(ml.ml_neg(10), ml.ml_add(ml.ml_add(ml.ml_power(ml.ml_sub(x, ml.ml_mrdivide(1, ml.sqrt(2))), 2), ml.ml_power(ml.ml_sub(z, ml.ml_mrdivide(1, ml.sqrt(2))), 2)), ml.ml_power(y, 2))))), '@(x,y,z)exp(-10*((x-1/sqrt(2)).^2+(z-1/sqrt(2)).^2+y.^2))'))
    g = spherefun('exp(-10*((x-1/sqrt(2)).^2 + (z-1/sqrt(2)).^2 + y.^2))')
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.norm(ml.ml_sub(f, g), ml.inf), 0), 27)
    f = spherefun(ml.ml_anon((lambda l, t: ml.ml_times(ml.cos(l), ml.sin(t))), '@(l,t)cos(l).*sin(t)'))
    g = spherefun('cos(l).*sin(t)')
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.norm(ml.ml_sub(f, g), ml.inf), 0), 28)
    try:
        f = spherefun('x.*y.*z.*w')
        pass_ = ml.ml_set_cow(pass_, ml.false, 29)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set_cow(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:SPHEREFUN:constructor:str2op:depvars'), 29)
    f = spherefun(ml.zeros(5, 4))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, f)
    n = _out_0
    m = _out_1
    pass_ = ml.ml_set_cow(pass_, (ml.ml_bool(ml.ml_eq(m, 5)) and ml.ml_bool(ml.ml_eq(n, 4))), 30)
    return pass_

def redefine_function_handle(f: Any = _UNSET) -> Any:
    if ml.ml_bool(ml.ml_eq(ml.nargin(f), 3)):
        f = (lambda f=f: ml.ml_anon((lambda lam, th: spherefun.sphf2cartf(f, lam, th, 0)), '@(lam,th)spherefun.sphf2cartf(f,lam,th,0)'))()
    return f

def SampleError(h: Any = _UNSET, g: Any = _UNSET) -> Any:
    sample_error = ml.ml_empty()
    m = 6
    n = m
    _out_0, _out_1 = ml.ml_call_nargout(2, getPoints, m, n)
    x = _out_0
    y = _out_1
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, x, y)
    L2 = _out_0
    T2 = _out_1
    F = ml.ml_get(h, L2, T2)
    approx = ml.ml_dispatch('fevalm', g, x, y)
    sample_error = ml.norm(ml.ml_sub(ml.ml_get(F, ml.ML_COLON), ml.ml_get(approx, ml.ML_COLON)), ml.inf)
    return sample_error

def getPoints(m: Any = _UNSET, n: Any = _UNSET) -> Any:
    _nargout = ml.nargout()
    with ml.nargout_context(1):
        x = ml.ml_empty()
        y = ml.ml_empty()
        x = trigpts(ml.ml_mtimes(2, n), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi))
        y = ml.ml_transpose(ml.linspace(0, ml.pi, m))
        return ml.ml_return_n(_nargout, x, y)
