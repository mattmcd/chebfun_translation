"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfun/test_laplacian.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
chebpts = LazySymbol('chebfun_target.translated.chebpts', 'chebpts')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')
trigpts = LazySymbol('chebfun_target.translated.trigpts', 'trigpts')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_laplacian() -> Any:
    pass_ = ml.ml_empty()
    err = ml.ml_empty()
    tol = ml.ml_mtimes(ml.ml_mtimes(4, 1e4), ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    err = ml.ml_empty()
    k = 1
    for ell in ml.ml_iter(ml.ml_horzcat(1, 2, 3, 4)):
        for m in ml.ml_iter(ml.ml_colon(1, ml.abs(ell))):
            jzero = ml.roots(chebfun((lambda ell=ell: ml.ml_anon((lambda x: ml.besselj(ell, x)), '@(x)besselj(ell,x)'))(), ml.ml_horzcat(ml.sqrt(ml.ml_add(ml.ml_mtimes(ml.ml_mpower(ml.ml_mrdivide(3, 4), 2), ml.ml_mpower(ml.pi, 2)), ml.ml_mpower(ell, 2))), ml.ml_mtimes(ml.ml_add(m, ml.ml_mrdivide(ell, 2)), ml.pi))))
            jzero = ml.ml_get(jzero, m)
            f = diskfun.harmonic(ell, m)
            lapf = ml.ml_dispatch('laplacian', f)
            err = ml.ml_set_cow(err, ml.ml_mrdivide(SampleError(ml.ml_mtimes(ml.ml_neg(ml.ml_mpower(jzero, 2)), f), lapf), ml.ml_mpower(jzero, 2)), k)
            pass_ = ml.ml_set_cow(pass_, ml.ml_lt(SampleError(ml.ml_mtimes(ml.ml_neg(ml.ml_mpower(jzero, 2)), f), lapf), ml.ml_mtimes(ml.ml_mpower(jzero, 2), tol)), k)
            k = ml.ml_add(k, 1)
    g = ml.ml_anon((lambda x, y: ml.ml_times(ml.exp(ml.ml_mtimes(ml.ml_neg(3), x)), ml.ml_power(y, 4))), '@(x,y)exp(-3*x).*y.^4')
    f = diskfun(g)
    lapf = ml.ml_dispatch('laplacian', f)
    exact = ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_times(ml.ml_mtimes(ml.ml_mpower(ml.ml_neg(3), 2), ml.exp(ml.ml_mtimes(ml.ml_neg(3), x))), ml.ml_power(y, 4)), ml.ml_times(ml.ml_mtimes(12, ml.ml_power(y, 2)), ml.exp(ml.ml_mtimes(ml.ml_neg(3), x))))), '@(x,y)(-3)^2*exp(-3*x).*y.^4+12*y.^2.*exp(-3*x)')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(SampleError(diskfun(exact), lapf), ml.ml_mtimes(4e1, tol)), 11)
    lapf = ml.ml_dispatch('lap', f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(SampleError(diskfun(exact), lapf), ml.ml_mtimes(4e1, tol)), 12)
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
    F = ml.feval(h, L2, T2, 'polar')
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
