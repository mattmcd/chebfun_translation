"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spherefun/test_diff.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')
trigpts = LazySymbol('chebfun_target.translated.trigpts', 'trigpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_diff() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(2e2, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    f = spherefun(ml.ml_anon((lambda lam, th: ml.ml_times(ml.cos(lam), ml.sin(th))), '@(lam,th)cos(lam).*sin(th)'))
    fx = ml.diff(f, 1)
    exact = ml.ml_anon((lambda lam, th: ml.ml_sub(1, ml.ml_power(ml.ml_times(ml.cos(lam), ml.sin(th)), 2))), '@(lam,th)1-(cos(lam).*sin(th)).^2')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(SampleError(exact, fx), tol), 1)
    fy = ml.diff(f, 2)
    exact = ml.ml_anon((lambda lam, th: ml.ml_times(ml.ml_times(ml.ml_times(ml.ml_neg(ml.cos(lam)), ml.sin(th)), ml.sin(lam)), ml.sin(th))), '@(lam,th)-cos(lam).*sin(th).*sin(lam).*sin(th)')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(SampleError(exact, fy), tol), 2)
    fz = ml.diff(f, 3)
    exact = ml.ml_anon((lambda lam, th: ml.ml_times(ml.ml_times(ml.ml_neg(ml.cos(lam)), ml.sin(th)), ml.cos(th))), '@(lam,th)-cos(lam).*sin(th).*cos(th)')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(SampleError(exact, fz), tol), 3)
    f = spherefun(ml.ml_anon((lambda lam, th: ml.cos(th)), '@(lam,th)cos(th)'))
    fx = ml.diff(f, 1)
    exact = ml.ml_anon((lambda lam, th: ml.ml_times(ml.ml_times(ml.ml_neg(ml.cos(lam)), ml.sin(th)), ml.cos(th))), '@(lam,th)-cos(lam).*sin(th).*cos(th)')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(SampleError(exact, fx), tol), 4)
    fy = ml.diff(f, 2)
    exact = ml.ml_anon((lambda lam, th: ml.ml_times(ml.ml_times(ml.ml_neg(ml.sin(lam)), ml.sin(th)), ml.cos(th))), '@(lam,th)-sin(lam).*sin(th).*cos(th)')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(SampleError(exact, fy), tol), 5)
    fz = ml.diff(f, 3)
    exact = ml.ml_anon((lambda lam, th: ml.ml_sub(1, ml.ml_power(ml.cos(th), 2))), '@(lam,th)1-cos(th).^2')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(SampleError(exact, fz), tol), 6)
    a = ml.ml_mrdivide(1, ml.sqrt(2))
    f = spherefun((lambda a=a: ml.ml_anon((lambda lam, th: ml.ml_times(ml.sin(ml.ml_sub(lam, a)), ml.sin(th))), '@(lam,th)sin(lam-a).*sin(th)'))())
    fx = ml.diff(f, 1)
    exact = (lambda a=a: ml.ml_anon((lambda lam, th: ml.ml_mtimes(0.25, ml.ml_sub(ml.ml_sub(ml.ml_times(ml.ml_times(ml.ml_mtimes(2, ml.cos(lam)), ml.cos(ml.ml_mtimes(2, th))), ml.sin(ml.ml_sub(lam, a))), ml.sin(ml.ml_sub(ml.ml_mtimes(2, lam), a))), ml.ml_mtimes(3, ml.sin(a))))), '@(lam,th)0.25*(2*cos(lam).*cos(2*th).*sin(lam-a)-sin(2*lam-a)-3*sin(a))'))()
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(SampleError(exact, fx), tol), 7)
    fy = ml.diff(f, 2)
    exact = (lambda a=a: ml.ml_anon((lambda lam, th: ml.ml_mtimes(0.25, ml.ml_add(ml.ml_add(ml.ml_times(ml.ml_times(ml.ml_mtimes(2, ml.sin(lam)), ml.cos(ml.ml_mtimes(2, th))), ml.sin(ml.ml_sub(lam, a))), ml.cos(ml.ml_sub(ml.ml_mtimes(2, lam), a))), ml.ml_mtimes(3, ml.cos(a))))), '@(lam,th)0.25*(2*sin(lam).*cos(2*th).*sin(lam-a)+cos(2*lam-a)+3*cos(a))'))()
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(SampleError(exact, fy), tol), 8)
    fz = ml.diff(f, 3)
    exact = (lambda a=a: ml.ml_anon((lambda lam, th: ml.ml_times(ml.ml_mtimes(ml.ml_neg(0.5), ml.sin(ml.ml_sub(lam, a))), ml.sin(ml.ml_mtimes(2, th)))), '@(lam,th)-0.5*sin(lam-a).*sin(2*th)'))()
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(SampleError(exact, fz), tol), 9)
    lam0 = ml.ml_mrdivide(ml.pi, ml.sqrt(2))
    th0 = ml.ml_mrdivide(ml.ml_sub(ml.sqrt(5), 2), 2)
    sig2 = 1
    r2 = (lambda lam0=lam0, th0=th0: ml.ml_anon((lambda lam, th: ml.ml_mtimes(2, ml.ml_sub(ml.ml_sub(1, ml.ml_times(ml.ml_mtimes(ml.sin(th), ml.sin(th0)), ml.cos(ml.ml_sub(lam, lam0)))), ml.ml_mtimes(ml.cos(th), ml.cos(th0))))), '@(lam,th)2*(1-(sin(th)*sin(th0)).*cos(lam-lam0)-cos(th)*cos(th0))'))()
    f = (lambda r2=r2, sig2=sig2: ml.ml_anon((lambda lam, th: ml.exp(ml.ml_mtimes(ml.ml_neg(sig2), ml.ml_get(r2, lam, th)))), '@(lam,th)exp(-sig2*r2(lam,th))'))()
    fx = ml.diff(spherefun(f), 1)
    exact = (lambda lam0=lam0, r2=r2, sig2=sig2, th0=th0: ml.ml_anon((lambda lam, th: ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(0.5), sig2), ml.exp(ml.ml_mtimes(ml.ml_neg(sig2), ml.ml_get(r2, lam, th)))), ml.ml_add(ml.ml_times(ml.ml_times(ml.ml_mtimes(2, ml.cos(lam)), ml.cos(th0)), ml.sin(ml.ml_mtimes(2, th))), ml.ml_mtimes(ml.ml_sub(ml.ml_sub(ml.cos(ml.ml_sub(ml.ml_mtimes(2, lam), lam0)), ml.ml_mtimes(3, ml.cos(lam0))), ml.ml_times(ml.ml_times(ml.ml_mtimes(2, ml.cos(lam)), ml.cos(ml.ml_sub(lam, lam0))), ml.cos(ml.ml_mtimes(2, th)))), ml.sin(th0))))), '@(lam,th)-0.5*sig2*exp(-sig2*r2(lam,th)).*(2*cos(lam).*cos(th0).*sin(2*th)+(cos(2*lam-lam0)-3*cos(lam0)-2*cos(lam).*cos(lam-lam0).*cos(2*th))*sin(th0))'))()
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(SampleError(exact, fx), tol), 10)
    return pass_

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
