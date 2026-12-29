"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfun/test_diff.m via matlab-backends (NumPy)."""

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

def test_diff() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(2e2, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    f = diskfun(ml.ml_anon((lambda th, r: ml.ml_times(ml.ml_power(r, 3), ml.ml_add(ml.sin(th), ml.cos(th)))), '@(th,r)r.^3.*(sin(th)+cos(th))'), 'polar')
    fx = ml.diff(f, 1)
    exact = ml.ml_anon((lambda th, r: ml.ml_times(ml.ml_power(r, 2), ml.ml_add(ml.ml_add(ml.ml_mtimes(2, ml.ml_power(ml.cos(th), 2)), ml.ml_times(ml.ml_mtimes(2, ml.sin(th)), ml.cos(th))), 1))), '@(th,r)r.^2.*(2*(cos(th)).^2+2*sin(th).*cos(th)+1)')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(SampleError(exact, fx), tol), 1)
    fy = ml.diff(f, 2)
    exact = ml.ml_anon((lambda th, r: ml.ml_times(ml.ml_power(r, 2), ml.ml_add(ml.ml_add(ml.ml_mtimes(3, ml.ml_power(ml.sin(th), 2)), ml.ml_power(ml.cos(th), 2)), ml.ml_times(ml.ml_mtimes(2, ml.sin(th)), ml.cos(th))))), '@(th,r)r.^2.*(3*sin(th).^2+cos(th).^2+2*sin(th).*cos(th))')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(SampleError(exact, fy), tol), 2)
    a = ml.ml_mrdivide(ml.pi, 4)
    f = diskfun((lambda a=a: ml.ml_anon((lambda th, r: ml.ml_times(r, ml.sin(ml.ml_sub(th, a)))), '@(th,r)r.*sin((th-a))'))(), 'polar')
    fx = ml.diff(f, 1)
    exact = (lambda a=a: ml.ml_anon((lambda th, r: ml.ml_add(ml.ml_neg(ml.sin(a)), ml.ml_mtimes(0, th))), '@(th,r)-sin(a)+0*th'))()
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(SampleError(exact, fx), tol), 3)
    fy = ml.diff(f, 2)
    exact = (lambda a=a: ml.ml_anon((lambda th, r: ml.ml_add(ml.cos(a), ml.ml_mtimes(0, th))), '@(th,r)cos(a)+0*th'))()
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(SampleError(exact, fy), tol), 4)
    g = ml.ml_anon((lambda x, y: ml.ml_mtimes(ml.ml_mrdivide(4, ml.pi), ml.exp(ml.ml_mtimes(ml.ml_neg(4), ml.ml_add(ml.ml_power(ml.ml_sub(x, 0.3), 2), ml.ml_power(ml.ml_add(y, 0.4), 2)))))), '@(x,y)4/pi*exp(-4*((x-.3).^2+(y+.4).^2))')
    f = diskfun(g)
    fx = ml.diff(f, 1)
    exact = ml.ml_anon((lambda x, y: ml.ml_times(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_neg(32), ml.pi), ml.ml_sub(x, 0.3)), ml.exp(ml.ml_mtimes(ml.ml_neg(4), ml.ml_add(ml.ml_power(ml.ml_sub(x, 0.3), 2), ml.ml_power(ml.ml_add(y, 0.4), 2)))))), '@(x,y)-32/pi*(x-.3).*exp(-4*((x-.3).^2+(y+.4).^2))')
    exact = redefine_function_handle(exact)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(SampleError(exact, fx), ml.ml_mtimes(2e1, tol)), 5)
    fx = ml.ml_dispatch('diffx', f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(SampleError(exact, fx), ml.ml_mtimes(2e1, tol)), 6)
    fy = ml.diff(f, 2)
    exact = ml.ml_anon((lambda x, y: ml.ml_times(ml.ml_mtimes(ml.ml_mrdivide(ml.ml_neg(32), ml.pi), ml.ml_add(y, 0.4)), ml.exp(ml.ml_mtimes(ml.ml_neg(4), ml.ml_add(ml.ml_power(ml.ml_sub(x, 0.3), 2), ml.ml_power(ml.ml_add(y, 0.4), 2)))))), '@(x,y)-32/pi*(y+.4).*exp(-4*((x-.3).^2+(y+.4).^2))')
    exact = redefine_function_handle(exact)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(SampleError(exact, fy), ml.ml_mtimes(2e1, tol)), 7)
    fy = ml.ml_dispatch('diffy', f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(SampleError(exact, fy), ml.ml_mtimes(2e1, tol)), 8)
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
