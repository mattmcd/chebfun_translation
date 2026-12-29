"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfun/test_feval.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_feval() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    ml.rng(9)
    f = ml.ml_anon((lambda t, r: ml.sin(ml.ml_times(ml.ml_times(ml.ml_power(r, 2), ml.cos(t)), ml.sin(t)))), '@(t,r)sin(r.^2.*cos(t).*sin(t))')
    g = diskfun(f, 'polar')
    R = ml.rand()
    TH = ml.ml_mtimes(ml.rand(), ml.pi)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.feval(g, TH, R, 'polar'), ml.ml_get(f, TH, R))), tol), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.feval(g, TH, R, 'polar'), ml.ml_get(f, TH, R))), tol), 2)
    TH = ml.ml_sub(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), ml.rand(10, 1)), ml.pi)
    R = ml.ml_sub(ml.ml_mtimes(2, ml.rand(10, 1)), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.feval(g, TH, R, 'polar'), ml.ml_get(f, TH, R))), tol), 3)
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    TH = ml.ml_mtimes(ml.pi, ml.rand(1, 10))
    R = ml.rand(1, 10)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(g, TH, R, 'polar'), ml.ml_get(f, TH, R))), tol), 4)
    TH = ml.ml_mtimes(ml.pi, ml.rand(2, 10))
    R = ml.rand(2, 10)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(g, TH, R, 'polar'), ml.ml_get(f, TH, R)), ml.inf), tol), 5)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, ml.rand(3, 1))
    TH = _out_0
    R = _out_1
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(g, TH, R, 'polar'), ml.ml_get(f, TH, R)), ml.inf), tol), 6)
    f = ml.ml_anon((lambda x, y: ml.sin(ml.ml_times(x, y))), '@(x,y)sin(x.*y)')
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, ml.ml_sub(ml.rand(3, 2), 0.5))
    X = _out_0
    Y = _out_1
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(g, X, Y), ml.ml_get(f, X, Y)), ml.inf), tol), 7)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(g, X, Y), ml.ml_get(f, X, Y)), ml.inf), tol), 8)
    X = ml.ml_sub(ml.rand(10, 1), 0.5)
    Y = ml.ml_sub(ml.rand(10, 1), 0.5)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(g, X, Y), ml.ml_get(f, X, Y)), ml.inf), tol), 9)
    f = ml.ml_anon((lambda x, y, z: ml.ml_times(ml.sin(ml.ml_times(x, y)), ml.ml_power(z, 2))), '@(x,y,z)sin(x.*y).*(z.^2)')
    D = diskfun(ml.ml_anon((lambda x, y: ml.sin(ml.ml_times(x, y))), '@(x,y)sin(x.*y)'))
    g = (lambda D=D: ml.ml_anon((lambda x, y, z: ml.ml_times(ml.feval(D, x, y), ml.ml_power(z, 2))), '@(x,y,z)feval(D,x,y).*z.^2'))()
    gp = (lambda D=D: ml.ml_anon((lambda t, r, z: ml.ml_times(ml.feval(D, t, r, 'polar'), ml.ml_power(z, 2))), "@(t,r,z)feval(D,t,r,'polar').*z.^2"))()
    _out_0, _out_1, _out_2 = ml.ml_call_nargout(3, ml.meshgrid, ml.linspace(ml.ml_neg(ml.pi), ml.pi, 10), ml.linspace(0, 1, 10), ml.linspace(0, 1, 10))
    tt = _out_0
    rr = _out_1
    zz = _out_2
    xx = ml.ml_times(rr, ml.cos(tt))
    yy = ml.ml_times(rr, ml.sin(tt))
    gv = ml.ml_get(g, xx, yy, zz)
    fv = ml.ml_get(f, xx, yy, zz)
    gpv = ml.ml_get(gp, tt, rr, zz)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(gv, ml.ML_COLON), ml.ml_get(fv, ml.ML_COLON)), ml.inf), tol), 10)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(gpv, ml.ML_COLON), ml.ml_get(fv, ml.ML_COLON)), ml.inf), tol), 11)
    try:
        y = ml.ml_get(g, 1, 1)
        pass_ = ml.ml_set_cow(pass_, ml.false, 12)
    except Exception as _raw_exc:
        ME = ml.ml_wrap_exception(_raw_exc)
        pass_ = ml.ml_set_cow(pass_, ml.strcmp(ml.ml_getfield(ME, 'identifier'), 'CHEBFUN:DISKFUN:FEVAL:pointsNotOnDisk'), 12)
    return pass_
