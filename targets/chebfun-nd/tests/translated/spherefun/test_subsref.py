"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spherefun/test_subsref.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')
spherefunv = LazySymbol('chebfun_nd.translated.spherefunv._class', 'spherefunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_subsref(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    ff = (lambda x, y, z: ml.ml_times(z, ml.sin(ml.ml_times(x, ml.ml_sub(y, 0.1)))))
    f = spherefun(ff)
    x = ml.ml_mrdivide(1, ml.sqrt(3))
    y = ml.ml_mrdivide(1, ml.sqrt(3))
    z = ml.ml_mrdivide(ml.ml_neg(1), ml.sqrt(3))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(f, x, y, z), ml.ml_get(ff, x, y, z))), tol), 1)
    ff = (lambda lam, th: ml.exp(ml.ml_times(ml.ml_times(ml.cos(lam), ml.sin(th)), ml.cos(th))))
    f = spherefun(ff)
    lam = ml.ml_mrdivide(ml.pi, 3)
    th = ml.ml_mrdivide(ml.pi, 4)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(f, lam, th), ml.ml_get(ff, lam, th))), tol), 2)
    ff = (lambda lam, th: ml.exp(ml.ml_times(ml.ml_times(ml.cos(lam), ml.sin(th)), ml.cos(th))))
    f = spherefun(ff)
    th1 = 0.2
    slice1 = chebfun((lambda ff=ff, th1=th1: (lambda lam: ml.feval(ff, lam, th1)))(), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi), 'trig')
    th2 = 0.7
    slice2 = chebfun((lambda ff=ff, th2=th2: (lambda lam: ml.feval(ff, lam, th2)))(), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi), 'trig')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_transpose(ml.ml_get(f, ml.ML_COLON, ml.ml_horzcat(th1, th2))), ml.ml_horzcat(slice1, slice2))), tol), 3)
    ff = (lambda lam, th: ml.exp(ml.ml_times(ml.ml_times(ml.cos(lam), ml.sin(th)), ml.cos(th))))
    f = spherefun(ff)
    lam1 = 0.2
    slice1 = chebfun((lambda ff=ff, lam1=lam1: (lambda th: ml.feval(ff, lam1, th)))(), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi), 'trig')
    lam2 = 0.7
    slice2 = chebfun((lambda ff=ff, lam2=lam2: (lambda th: ml.feval(ff, lam2, th)))(), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi), 'trig')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(f, ml.ml_horzcat(th1, th2), ml.ML_COLON), ml.ml_horzcat(slice1, slice2))), tol), 4)
    ff = (lambda x, y, z: ml.ml_times(z, ml.sin(ml.ml_times(x, ml.ml_sub(y, 0.1)))))
    f = spherefun(ff)
    z = 0.1
    th = ml.acos(z)
    slice = chebfun((lambda ff=ff, th=th, z=z: (lambda lam: ml.feval(ff, ml.ml_times(ml.cos(lam), ml.sin(th)), ml.ml_times(ml.sin(lam), ml.sin(th)), z)))(), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi), 'trig')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(f, ml.ML_COLON, ml.ML_COLON, z), slice)), tol), 5)
    ff = (lambda x, y, z: ml.ml_times(z, ml.sin(ml.ml_times(x, ml.ml_sub(y, 0.1)))))
    f = spherefun(ff)
    x = 0.1
    slice = chebfun((lambda ff=ff, x=x: (lambda t: ml.feval(ff, x, ml.ml_times(ml.sqrt(ml.ml_sub(1, ml.ml_power(x, 2))), ml.cos(t)), ml.ml_times(ml.sqrt(ml.ml_sub(1, ml.ml_power(x, 2))), ml.sin(t)))))(), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi), 'trig')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(f, x, ml.ML_COLON, ml.ML_COLON), slice)), tol), 6)
    ff = (lambda x, y, z: ml.ml_times(z, ml.sin(ml.ml_times(x, ml.ml_sub(y, 0.1)))))
    f = spherefun(ff)
    y = ml.ml_neg(0.4)
    slice = chebfun((lambda ff=ff, y=y: (lambda t: ml.feval(ff, ml.ml_times(ml.sqrt(ml.ml_sub(1, ml.ml_power(y, 2))), ml.cos(t)), y, ml.ml_times(ml.sqrt(ml.ml_sub(1, ml.ml_power(y, 2))), ml.sin(t)))))(), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi), 'trig')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(f, ml.ML_COLON, y, ml.ML_COLON), slice)), tol), 7)
    f = spherefun((lambda lam, th: ml.ml_times(ml.cos(lam), ml.sin(th))))
    pass_ = ml.ml_set_cow(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_getfield(f, 'rows'), chebfun((lambda lam: ml.cos(lam)), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi), 'trig'))), tol)) or ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_add(ml.ml_getfield(f, 'rows'), chebfun((lambda lam: ml.cos(lam)), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi), 'trig'))), tol))), 8)
    pass_ = ml.ml_set_cow(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_getfield(f, 'cols'), chebfun((lambda th: ml.sin(th)), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi), 'trig'))), tol)) or ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_add(ml.ml_getfield(f, 'cols'), chebfun((lambda th: ml.sin(th)), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi), 'trig'))), tol))), 9)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_getfield(f, 'domain'), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi, 0, ml.pi))), tol), 10)
    f = spherefun((lambda x, y, z: ml.ml_add(z, ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, x), y)))))
    g = chebfun((lambda t: ml.ml_power(t, 2)), ml.ml_horzcat(ml.ml_neg(1.5), 1.5))
    h_true = spherefun((lambda x, y, z: ml.ml_power(ml.ml_add(z, ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, x), y))), 2)))
    h = ml.ml_get(g, f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h, h_true)), tol), 11)
    G = chebfun((lambda t: ml.ml_horzcat(ml.ml_power(t, 2), t, ml.ml_neg(ml.ml_power(t, 2)))), ml.ml_horzcat(ml.ml_neg(1.5), 1.5))
    H_true = spherefunv((lambda x, y, z: ml.ml_power(ml.ml_add(z, ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, x), y))), 2)), (lambda x, y, z: ml.ml_add(z, ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, x), y)))), (lambda x, y, z: ml.ml_neg(ml.ml_power(ml.ml_add(z, ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, x), y))), 2))))
    H = ml.ml_get(G, f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(H, H_true)), tol), 12)
    return pass_
