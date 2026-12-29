"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfun/test_subsref.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_subsref(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    ff = ml.ml_anon((lambda x, y: ml.sin(ml.ml_times(x, ml.ml_sub(y, 0.1)))), '@(x,y)sin(x.*(y-.1))')
    f = diskfun(ff)
    x = ml.ml_mrdivide(1, ml.sqrt(3))
    y = ml.ml_mrdivide(1, ml.sqrt(3))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(f, x, y), ml.ml_get(ff, x, y))), tol), 1)
    r = ml.ml_mrdivide(1, 3)
    t = ml.ml_mrdivide(ml.pi, 7)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(f, t, r, 'polar'), ml.ml_get(ff, ml.ml_times(r, ml.cos(t)), ml.ml_times(r, ml.sin(t))))), tol), 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(f, x, y, 'cart'), ml.ml_get(ff, x, y))), tol), 3)
    ff = ml.ml_anon((lambda t, r: ml.exp(ml.ml_times(ml.ml_times(ml.ml_power(r, 2), ml.sin(t)), ml.cos(t)))), '@(t,r)exp(r.^2.*sin(t).*cos(t))')
    f = diskfun(ff, 'polar')
    th1 = 0.2
    slice1 = chebfun((lambda ff=ff, th1=th1: ml.ml_anon((lambda rad: ml.feval(ff, th1, rad)), '@(rad)feval(ff,th1,rad)'))())
    th2 = 1.7
    slice2 = chebfun((lambda ff=ff, th2=th2: ml.ml_anon((lambda rad: ml.feval(ff, th2, rad)), '@(rad)feval(ff,th2,rad)'))())
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_horzcat(ml.ml_get(f, th1, ml.ML_COLON), ml.ml_get(f, th2, ml.ML_COLON)), ml.ml_horzcat(slice1, slice2))), tol), 4)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(f, ml.ml_horzcat(th1, th2), ml.ML_COLON), ml.ml_horzcat(slice1, slice2))), tol), 5)
    r1 = 0.2
    slice1 = chebfun((lambda ff=ff, r1=r1: ml.ml_anon((lambda th: ml.feval(ff, th, r1)), '@(th)feval(ff,th,r1)'))(), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi), 'trig')
    r2 = 0.7
    slice2 = chebfun((lambda ff=ff, r2=r2: ml.ml_anon((lambda th: ml.feval(ff, th, r2)), '@(th)feval(ff,th,r2)'))(), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi), 'trig')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(f, ml.ML_COLON, ml.ml_horzcat(r1, r2)), ml.ml_horzcat(slice1, slice2))), tol), 6)
    r3 = ml.ml_neg(0.7)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(f, ml.ML_COLON, r2), ml.ml_get(f, ml.ML_COLON, r3))), tol), 7)
    f = diskfun(ml.ml_anon((lambda t, r: ml.ml_times(r, ml.cos(t))), '@(t,r)r.*cos(t)'), 'polar')
    pass_ = ml.ml_set_cow(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_getfield(f, 'rows'), chebfun(ml.ml_anon((lambda t: ml.cos(t)), '@(t)cos(t)'), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi), 'trig'))), tol)) or ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_add(ml.ml_getfield(f, 'rows'), chebfun(ml.ml_anon((lambda t: ml.cos(t)), '@(t)cos(t)'), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi), 'trig'))), tol))), 8)
    pass_ = ml.ml_set_cow(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_getfield(f, 'cols'), chebfun(ml.ml_anon((lambda r: r), '@(r)r')))), tol)) or ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_add(ml.ml_getfield(f, 'cols'), chebfun(ml.ml_anon((lambda r: r), '@(r)r')))), tol))), 9)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_getfield(f, 'domain'), ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi, 0, 1))), tol), 10)
    return pass_
