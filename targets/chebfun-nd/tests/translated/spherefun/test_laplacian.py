"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spherefun/test_laplacian.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')
trigpts = LazySymbol('chebfun_target.translated.trigpts', 'trigpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_laplacian() -> Any:
    pass_ = ml.ml_empty()
    err = ml.ml_empty()
    tol = ml.ml_mtimes(1e4, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    k = 1
    for ell in ml.ml_iter(ml.ml_horzcat(1, 2, 4, 5, 7, 8, 9)):
        for m in ml.ml_iter(ml.ml_colon(ml.ml_neg(ell), ell)):
            f = spherefun.sphharm(ell, m)
            lap = ml.ml_dispatch('laplacian', f)
            pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.numel(ml.ml_getfield(lap, 'pivotValues')), ml.numel(ml.ml_getfield(f, 'pivotValues'))), k, 1)
            err = ml.ml_set_cow(err, ml.ml_mrdivide(SampleError(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(ell), ml.ml_add(ell, 1)), f), lap), ml.ml_mtimes(ell, ml.ml_add(ell, 1))), k)
            pass_ = ml.ml_set_cow(pass_, ml.ml_lt(SampleError(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(ell), ml.ml_add(ell, 1)), f), lap), ml.ml_mtimes(ml.ml_mtimes(ell, ml.ml_add(ell, 1)), tol)), k, 2)
            k = ml.ml_add(k, 1)
    pass_ = ml.ml_ctranspose(ml.ml_get(pass_, ml.ML_COLON))
    lam0 = ml.ml_mrdivide(ml.pi, ml.sqrt(2))
    th0 = ml.ml_mrdivide(ml.ml_sub(ml.sqrt(5), 2), 2)
    sig2 = 1
    r2 = (lambda lam0=lam0, th0=th0: ml.ml_anon((lambda lam, th: ml.ml_mtimes(2, ml.ml_sub(ml.ml_sub(1, ml.ml_times(ml.ml_mtimes(ml.sin(th), ml.sin(th0)), ml.cos(ml.ml_sub(lam, lam0)))), ml.ml_mtimes(ml.cos(th), ml.cos(th0))))), '@(lam,th)2*(1-(sin(th)*sin(th0)).*cos(lam-lam0)-cos(th)*cos(th0))'))()
    f = (lambda r2=r2, sig2=sig2: ml.ml_anon((lambda lam, th: ml.exp(ml.ml_mtimes(ml.ml_neg(sig2), ml.ml_get(r2, lam, th)))), '@(lam,th)exp(-sig2*r2(lam,th))'))()
    exact = (lambda r2=r2, sig2=sig2: ml.ml_anon((lambda lam, th: ml.ml_times(ml.ml_mtimes(sig2, ml.exp(ml.ml_mtimes(ml.ml_neg(sig2), ml.ml_get(r2, lam, th)))), ml.ml_add(ml.ml_neg(4), ml.ml_times(ml.ml_get(r2, lam, th), ml.ml_sub(2, ml.ml_mtimes(sig2, ml.ml_add(ml.ml_neg(4), ml.ml_get(r2, lam, th)))))))), '@(lam,th)sig2*exp(-sig2*r2(lam,th)).*(-4+r2(lam,th).*(2-sig2*(-4+r2(lam,th))))'))()
    lap = ml.ml_dispatch('laplacian', spherefun(f))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(SampleError(exact, lap), ml.ml_mtimes(10, tol)), ml.ml_add(ml.ml_end(pass_, 0, 1), 1))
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
    F = ml.feval(h, L2, T2)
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
