"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfun/test_flipshiftrotate.m via matlab-backends (NumPy)."""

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

def test_flipshiftrotate() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    f1 = ml.ml_anon((lambda x, y: ml.ml_mtimes(10, ml.exp(ml.ml_sub(ml.ml_mtimes(ml.ml_neg(20), ml.ml_power(ml.ml_sub(x, 0.5), 2)), ml.ml_mtimes(20, ml.ml_power(ml.ml_add(y, 0.5), 2)))))), '@(x,y)10*exp(-20*(x-.5).^2-20*(y+.5).^2)')
    h1 = ml.ml_anon((lambda x, y: ml.ml_mtimes(10, ml.exp(ml.ml_sub(ml.ml_mtimes(ml.ml_neg(20), ml.ml_power(ml.ml_sub(ml.ml_neg(x), 0.5), 2)), ml.ml_mtimes(20, ml.ml_power(ml.ml_add(y, 0.5), 2)))))), '@(x,y)10*exp(-20*(-x-.5).^2-20*(y+.5).^2)')
    g1 = ml.ml_anon((lambda x, y: ml.ml_mtimes(10, ml.exp(ml.ml_sub(ml.ml_mtimes(ml.ml_neg(20), ml.ml_power(ml.ml_sub(x, 0.5), 2)), ml.ml_mtimes(20, ml.ml_power(ml.ml_add(ml.ml_neg(y), 0.5), 2)))))), '@(x,y)10*exp(-20*(x-.5).^2-20*(-y+.5).^2)')
    f = diskfun(f1)
    h = diskfun(h1)
    g = diskfun(g1)
    w = ml.ml_add(ml.ml_times(diskfun(ml.ml_anon((lambda x, y: x), '@(x,y)x')), ml.ml_add(ml.ml_add(g, h), f)), diskfun(ml.ml_anon((lambda x, y: y), '@(x,y)y')))
    r1 = (lambda f1=f1, g1=g1, h1=h1: ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_times(x, ml.ml_add(ml.ml_add(ml.ml_get(f1, x, y), ml.ml_get(h1, x, y)), ml.ml_get(g1, x, y))), y)), '@(x,y)x.*(f1(x,y)+h1(x,y)+g1(x,y))+y'))()
    ud = diskfun((lambda r1=r1: ml.ml_anon((lambda x, y: ml.ml_get(r1, x, ml.ml_neg(y))), '@(x,y)r1(x,-y)'))())
    lr = diskfun((lambda r1=r1: ml.ml_anon((lambda x, y: ml.ml_get(r1, ml.ml_neg(x), y)), '@(x,y)r1(-x,y)'))())
    tp = diskfun((lambda r1=r1: ml.ml_anon((lambda x, y: ml.ml_get(r1, y, x)), '@(x,y)r1(y,x)'))())
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.fliplr(f), h)), tol), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.flipud(f), g)), tol), 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.flipud(w), ud)), tol), 3)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.fliplr(w), lr)), tol), 4)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('flipxy', w), tp)), tol), 5)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('flipdim', w, 1), ud)), tol), 6)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_dispatch('flipdim', w, 2), lr)), tol), 7)
    th = ml.ml_horzcat(0, ml.ml_mrdivide(ml.pi, 2), ml.ml_mrdivide(ml.ml_mtimes(5, ml.pi), 7), ml.ml_mrdivide(ml.ml_neg(ml.pi), 3), ml.ml_mrdivide(ml.ml_neg(ml.pi), 4), ml.ml_mtimes(ml.ml_neg(5), ml.pi))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, trigpts(30, ml.ml_horzcat(ml.ml_neg(ml.pi), ml.pi)), chebpts(30, ml.ml_horzcat(0, 1)))
    theta = _out_0
    rad = _out_1
    w = ml.ml_anon((lambda t, r: ml.exp(ml.ml_sub(ml.ml_mtimes(ml.ml_neg(20), ml.ml_power(ml.ml_sub(ml.ml_times(r, ml.cos(t)), 0.5), 2)), ml.ml_times(20, ml.ml_power(ml.ml_times(r, ml.sin(t)), 2))))), '@(t,r)exp(-20*(r.*cos(t)-.5).^2-20.*(r.*sin(t)).^2)')
    f = diskfun(w, 'polar')
    for j in ml.ml_iter(ml.ml_colon(1, ml.length(th))):
        g = ml.ml_dispatch('rotate', f, ml.ml_get(th, j))
        m = ml.circshift(f, ml.ml_get(th, j))
        pass_ = ml.ml_set_cow(pass_, (ml.ml_bool(ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(w, ml.ml_sub(theta, ml.ml_get(th, j)), rad), ml.ml_get(g, theta, rad, 'polar'))), tol)) or ml.ml_bool(ml.ml_eq(ml.norm(ml.ml_sub(g, m)), 0))), ml.ml_add(j, 7))
    return pass_
