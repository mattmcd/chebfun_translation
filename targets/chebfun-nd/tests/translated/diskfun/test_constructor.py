"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfun/test_constructor.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')
trigpts = LazySymbol('chebfun_target.translated.trigpts', 'trigpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_constructor() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(2e3, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    f = ml.ml_anon((lambda t, r: ml.ml_add(ml.ml_power(ml.ml_times(r, ml.cos(t)), 2), ml.ml_power(ml.ml_times(r, ml.sin(t)), 2))), '@(t,r)(r.*cos(t)).^2+(r.*sin(t)).^2')
    g = diskfun(f, 'polar')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(SampleError(f, g), tol), 1)
    f = ml.ml_anon((lambda x, y: ml.exp(ml.ml_neg(ml.cos(ml.ml_mtimes(ml.pi, ml.ml_add(x, y)))))), '@(x,y)exp(-cos(pi*(x+y)))')
    g = diskfun(f)
    f = redefine_function_handle(f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(SampleError(f, g), tol), 2)
    f = ml.ml_anon((lambda t, r: ml.ml_sub(ml.ml_add(ml.cos(ml.ml_times(ml.ml_mtimes(ml.pi, r), ml.cos(t))), ml.sin(ml.ml_mtimes(5, ml.ml_times(r, ml.sin(t))))), 1)), '@(t,r)cos(pi*r.*cos(t))+sin(5*(r.*sin(t)))-1')
    g = diskfun(f, 'polar')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(SampleError(f, g), tol), 3)
    f = ml.ml_anon((lambda x, y: ml.exp(y)), '@(x,y)exp(y)')
    g = diskfun(f, 'cart')
    f = redefine_function_handle(f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(SampleError(f, g), tol), 4)
    f = ml.ml_anon((lambda x, y: ml.ml_sub(1, ml.exp(x))), '@(x,y)1-exp(x)')
    g = diskfun(f)
    f = redefine_function_handle(f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(SampleError(f, g), tol), 5)
    f = ml.ml_anon((lambda x, y: ml.ml_add(ml.exp(ml.ml_neg(x)), ml.exp(ml.ml_neg(y)))), '@(x,y)exp(-x)+exp(-y)')
    g = diskfun(f)
    f = redefine_function_handle(f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(SampleError(f, g), tol), 6)
    f = ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(ml.ml_mtimes(2, x), y))), '@(x,y)cos(2*x.*y)')
    g = diskfun(f)
    f = redefine_function_handle(f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(SampleError(f, g), tol), 7)
    f = ml.ml_anon((lambda x, y: ml.sin(ml.ml_times(x, y))), '@(x,y)sin(x.*y)')
    g = diskfun(f)
    f = redefine_function_handle(f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(SampleError(f, g), tol), 8)
    f = ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_sub(ml.sin(ml.ml_mtimes(ml.ml_mtimes(11, ml.pi), x)), ml.sin(ml.ml_mtimes(ml.ml_mtimes(3, ml.pi), x))), ml.sin(y))), '@(x,y)sin(11*pi*x)-sin(3*pi*x)+sin(y)')
    g = diskfun(f)
    f = redefine_function_handle(f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(SampleError(f, g), tol), 9)
    f = ml.ml_anon((lambda x, y: ml.sech(ml.ml_add(ml.cos(ml.ml_mtimes(9, y)), ml.sin(ml.ml_mtimes(7, ml.ml_sub(x, 1)))))), '@(x,y)sech(cos(9*y)+sin(7*(x-1)))')
    g = diskfun(f)
    f = redefine_function_handle(f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(SampleError(f, g), ml.ml_mtimes(2e1, tol)), 10)
    f = ml.ml_anon((lambda x, y: ml.ml_mtimes(0, x)), '@(x,y)0*x')
    g = diskfun(f)
    h = diskfun(f, 'polar')
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.norm(g, ml.inf), 0), 11)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.norm(h, ml.inf), 0), 12)
    f = diskfun(ml.ml_anon((lambda x, y: ml.cos(x)), '@(x,y)cos(x)'))
    g = diskfun(ml.ml_anon((lambda x, y: ml.cos(x)), '@(x,y)cos(x)'), 'vectorize')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g)), tol), 13)
    f = diskfun(ml.ml_anon((lambda t, r: ml.ml_times(r, ml.sin(t))), '@(t,r)r.*sin(t)'), 'polar')
    g = diskfun(ml.ml_anon((lambda t, r: ml.ml_mtimes(r, ml.sin(t))), '@(t,r)r*sin(t)'), 'polar', 'vectorize')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g)), tol), 14)
    f = diskfun(ml.ml_anon((lambda x, y: ml.ml_times(x, y)), '@(x,y)x.*y'))
    g = diskfun(ml.ml_anon((lambda x, y: ml.ml_mtimes(x, y)), '@(x,y)x*y'), 'vectorize')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g)), tol), 15)
    f = diskfun(ml.ml_anon((lambda x, y: 1), '@(x,y)1'))
    g = diskfun(ml.ml_anon((lambda x, y: 1), '@(x,y)1'), 'vectorize')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g)), tol), 16)
    f = diskfun(ml.ml_anon((lambda x, y: ml.ml_add(1, ml.ml_times(x, ml.sin(ml.ml_times(ml.ml_sub(x, 0.5), y))))), '@(x,y)1+x.*sin((x-.5).*y)'))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, f)
    m = _out_0
    n = _out_1
    F = ml.ml_dispatch('sample', f, ml.ml_add(m, ml.mod(m, 2)), n)
    g = diskfun(F)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g)), tol), 17)
    f = diskfun(ml.ml_anon((lambda x, y: ml.ml_add(1, ml.ml_mtimes(0, x))), '@(x,y)1+0*x'))
    F = ml.ones(1, 1)
    g = diskfun(F)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g)), tol), 18)
    f = diskfun(ml.ml_anon((lambda x, y: ml.exp(ml.ml_mtimes(ml.ml_neg(10), ml.ml_add(ml.ml_power(ml.ml_sub(x, 0.1), 2), ml.ml_power(y, 2))))), '@(x,y)exp(-10*((x-.1).^2+y.^2))'))
    C = ml.ml_dispatch('coeffs2', f)
    g = diskfun(C, 'coeffs')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g)), tol), 19)
    ff = ml.ml_anon((lambda x, y: ml.exp(ml.ml_mtimes(ml.ml_neg(10), ml.ml_add(ml.ml_power(ml.ml_sub(x, 0.1), 2), ml.ml_power(y, 2))))), '@(x,y)exp(-10*((x-.1).^2+y.^2))')
    f = diskfun(ff, 5)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.rank(f), 5), 20)
    f = diskfun(ff, 6)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.rank(f), 6), 21)
    f = diskfun(ff)
    g = diskfun(f, 7)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.rank(g), 7), 22)
    ff = ml.ml_anon((lambda t, r: ml.exp(ml.ml_mtimes(ml.ml_neg(10), ml.ml_add(ml.ml_power(ml.ml_sub(ml.ml_times(r, ml.cos(t)), 0.1), 2), ml.ml_power(ml.ml_times(r, ml.sin(t)), 2))))), '@(t,r)exp(-10*((r.*cos(t)-.1).^2+(r.*sin(t)).^2))')
    f = diskfun(ff, 5, 'polar')
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.rank(f), 5), 23)
    g = diskfun(f, 0)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.rank(g), 0), 24)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(g), tol), 25)
    try:
        f = diskfun(ff, ml.ml_neg(1))
        pass_ = ml.ml_set_cow(pass_, ml.false, 26)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set_cow(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:DISKFUN:constructor:parseInputs:domain3'), 26)
    ff = ml.ml_anon((lambda x, y: ml.exp(ml.ml_mtimes(ml.ml_neg(10), ml.ml_add(ml.ml_power(ml.ml_sub(x, 0.1), 2), ml.ml_power(y, 2))))), '@(x,y)exp(-10*((x-.1).^2+y.^2))')
    f = diskfun(ff)
    g = diskfun(ff, 'eps', 1e-5)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.rank(g), ml.rank(f)), 27)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, f)
    mf = _out_0
    nf = _out_1
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, g)
    mg = _out_0
    ng = _out_1
    pass_ = ml.ml_set_cow(pass_, (ml.ml_bool(ml.ml_lt(mg, mf)) and ml.ml_bool(ml.ml_lt(ng, nf))), 28)
    f = diskfun(1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.norm(ml.ml_sub(f, 1), ml.inf), 0), 29)
    f = diskfun(ml.ml_anon((lambda x, y: ml.exp(ml.ml_mtimes(ml.ml_neg(10), ml.ml_add(ml.ml_power(ml.ml_sub(x, 0.1), 2), ml.ml_power(y, 2))))), '@(x,y)exp(-10*((x-.1).^2+y.^2))'))
    g = diskfun('exp(-10*((x-.1).^2  + y.^2))')
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.norm(ml.ml_sub(f, g), ml.inf), 0), 30)
    f = diskfun(ml.ml_anon((lambda t, r: ml.ml_times(r, ml.cos(t))), '@(t,r)r.*cos(t)'), 'polar')
    g = diskfun('y.*cos(x)', 'polar')
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.norm(ml.ml_sub(f, g), ml.inf), 0), 31)
    try:
        f = diskfun('x.*y.*z')
        pass_ = ml.ml_set_cow(pass_, ml.false, 32)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set_cow(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:DISKFUN:constructor:str2op:depvars'), 32)
    f = diskfun(ml.zeros(5, 4))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, f)
    n = _out_0
    m = _out_1
    pass_ = ml.ml_set_cow(pass_, (ml.ml_bool(ml.ml_eq(m, 5)) and ml.ml_bool(ml.ml_eq(n, 4))), 33)
    m = 24
    n = 10
    f = diskfun(ml.ml_anon((lambda x, y: ml.exp(ml.ml_mtimes(ml.ml_neg(10), ml.ml_add(ml.ml_power(ml.ml_sub(x, ml.ml_mrdivide(0.5, ml.sqrt(2))), 2), ml.ml_power(ml.ml_sub(y, ml.ml_mrdivide(0.5, ml.sqrt(2))), 2))))), '@(x,y)exp(-10*((x-0.5/sqrt(2)).^2+(y-0.5/sqrt(2)).^2))'), ml.ml_horzcat(m, n))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.length, f)
    nf = _out_0
    mf = _out_1
    pass_ = ml.ml_set_cow(pass_, (ml.ml_bool(ml.ml_eq(mf, ml.ml_add(m, 1))) and ml.ml_bool(ml.ml_eq(nf, ml.ml_mtimes(2, n)))), 34)
    return pass_

def SampleError(h: Any = _UNSET, g: Any = _UNSET) -> Any:
    sample_error = ml.ml_empty()
    m = 7
    n = ml.ml_sub(m, 1)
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
        y = chebpts(m)
        y = ml.ml_get(y, ml.ml_colon(ml.ceil(ml.ml_mrdivide(m, 2)), ml.ml_end(y, 0, 1)))
        return ml.ml_return_n(_nargout, x, y)

def redefine_function_handle(f: Any = _UNSET) -> Any:
    f = (lambda f=f: ml.ml_anon((lambda th, r: diskfun.pol2cartf(f, th, r)), '@(th,r)diskfun.pol2cartf(f,th,r)'))()
    return f
