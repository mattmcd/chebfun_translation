"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_guide.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfun2v = LazySymbol('chebfun_nd.translated.chebfun2v._class', 'chebfun2v')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_guide(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e3, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    f = chebfun2(ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(x, y))), '@(x,y)cos(x.*y)'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_dispatch('sum2', f), 3.784332281468732)), tol), 1)
    x = chebfun2(ml.ml_anon((lambda x, y: x), '@(x,y)x'), ml.ml_horzcat(ml.ml_neg(2), 3, ml.ml_neg(4), 4))
    y = chebfun2(ml.ml_anon((lambda x, y: y), '@(x,y)y'), ml.ml_horzcat(ml.ml_neg(2), 3, ml.ml_neg(4), 4))
    op = ml.ml_anon((lambda x, y: ml.ml_rdivide(1, ml.ml_add(2, ml.cos(ml.ml_add(ml.ml_add(0.25, ml.ml_times(ml.ml_power(x, 2), y)), ml.ml_power(y, 2)))))), '@(x,y)1./(2+cos(.25+x.^2.*y+y.^2))')
    g = ml.ml_add(2, ml.cos(ml.ml_add(ml.ml_add(0.25, ml.ml_times(ml.ml_power(x, 2), y)), ml.ml_power(y, 2))))
    f = ml.ml_rdivide(1, g)
    x = ml.linspace(ml.ml_neg(2), 3)
    y = ml.linspace(ml.ml_neg(4), 4)
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, x, y)
    xx = _out_0
    yy = _out_1
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(f, xx, yy), ml.ml_get(op, xx, yy)), ml.inf), ml.ml_mtimes(200, tol)), 2)
    f = chebfun2(ml.ml_anon((lambda z: ml.sin(z)), '@(z)sin(z)'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(f, ml.ml_add(1, 1j)), ml.sin(ml.ml_add(1, 1j)))), tol), 3)
    f = chebfun2(ml.ml_anon((lambda z: ml.ml_sub(ml.sin(z), ml.sinh(z))), '@(z)sin(z)-sinh(z)'), ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(1), 1)))
    x = ml.linspace(ml.ml_mtimes(ml.ml_neg(2), ml.pi), ml.ml_mtimes(2, ml.pi))
    _out_0, _out_1 = ml.ml_call_nargout(2, ml.meshgrid, x)
    xx = _out_0
    yy = _out_1
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_get(f, ml.ml_add(xx, ml.ml_mtimes(1j, yy))), ml.ml_get(f, xx, yy)), ml.inf), tol), 4)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_add(ml.ml_sub(ml.ml_get(f, ml.ml_add(xx, ml.ml_mtimes(1j, yy))), ml.sin(ml.ml_add(xx, ml.ml_mtimes(1j, yy)))), ml.sinh(ml.ml_add(xx, ml.ml_mtimes(1j, yy)))), ml.inf), ml.ml_mtimes(1e3, tol)), 5)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.sin(ml.ml_times(ml.ml_mtimes(10, x), y))), '@(x,y)sin(10*x.*y)'), ml.ml_horzcat(0, ml.ml_mrdivide(ml.pi, 4), 0, 3))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sum(f), ml.ml_ctranspose(chebfun(ml.ml_anon((lambda x: ml.ml_mrdivide(ml.ml_rdivide(ml.ml_power(ml.sin(ml.ml_mtimes(15, x)), 2), x), 5)), '@(x)sin(15*x).^2./x/5'), ml.ml_horzcat(0, ml.ml_mrdivide(ml.pi, 4)))))), tol), 6)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sum(f, 2), chebfun(ml.ml_anon((lambda y: ml.ml_mrdivide(ml.ml_rdivide(ml.ml_power(ml.sin(ml.ml_mrdivide(ml.ml_mtimes(ml.ml_mtimes(5, ml.pi), y), 4)), 2), y), 5)), '@(y)sin(5*pi*y/4).^2./y/5'), ml.ml_horzcat(0, 3)))), tol), 7)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_dispatch('sum2', f), ml.sum(ml.sum(f)))), tol), 8)
    F = ml.ml_anon((lambda x, y: ml.exp(ml.ml_neg(ml.ml_add(ml.ml_add(ml.ml_power(x, 2), ml.ml_power(y, 2)), ml.cos(ml.ml_times(ml.ml_mtimes(4, x), y)))))), '@(x,y)exp(-(x.^2+y.^2+cos(4*x.*y)))')
    I1 = ml.ml_dispatch('quad2d', F, ml.ml_neg(1), 1, ml.ml_neg(1), 1, 'AbsTol', tol)
    I2 = ml.sum(ml.sum(chebfun2(F)))
    I3 = ml.ml_dispatch('sum2', chebfun2(F))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(I1, I2)), tol), 9)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(I2, I3)), tol), 10)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(I1, I3)), tol), 11)
    f = chebfun2('exp(-(x.^2 + y.^2 +4*x.*y))')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.norm(f), ml.sqrt(ml.ml_dispatch('sum2', ml.ml_power(f, 2))))), tol), 12)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.exp(ml.ml_rdivide(ml.ml_neg(1), ml.ml_power(ml.ml_add(ml.sin(ml.ml_times(x, y)), x), 2)))), '@(x,y)exp(-1./(sin(x.*y)+x).^2)'))
    g = chebfun2(ml.ml_anon((lambda x, y: ml.cos(ml.exp(ml.ml_rdivide(ml.ml_neg(1), ml.ml_power(ml.ml_add(ml.sin(ml.ml_times(x, y)), x), 2))))), '@(x,y)cos(exp(-1./(sin(x.*y)+x).^2))'))
    h = chebfun2(ml.ml_anon((lambda x, y: ml.ml_power(ml.exp(ml.ml_rdivide(ml.ml_neg(1), ml.ml_power(ml.ml_add(ml.sin(ml.ml_times(x, y)), x), 2))), 5)), '@(x,y)(exp(-1./(sin(x.*y)+x).^2)).^5'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.cos(f), g)), tol), 13)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_power(f, 5), h)), tol), 14)
    runge = chebfun2(ml.ml_anon((lambda x, y: ml.ml_rdivide(1, ml.ml_add(ml.ml_add(0.01, ml.ml_power(x, 2)), ml.ml_power(y, 2)))), '@(x,y)1./(.01+x.^2+y.^2)'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_dispatch('mean2', runge), 3.796119578934828)), tol), 15)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.mean(ml.mean(runge)), 3.796119578934828)), tol), 16)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.exp(ml.ml_neg(ml.ml_add(ml.ml_add(ml.ml_power(x, 2), ml.ml_times(ml.ml_mtimes(3, x), y)), ml.ml_power(y, 2))))), '@(x,y)exp(-(x.^2+3*x.*y+y.^2))'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.cumsum(ml.cumsum(f), 2), ml.ml_dispatch('cumsum2', f))), tol), 17)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.ml_add(ml.cos(ml.ml_times(ml.ml_mtimes(10, x), ml.ml_power(y, 2))), ml.exp(ml.ml_neg(ml.ml_power(x, 2))))), '@(x,y)cos(10*x.*y.^2)+exp(-x.^2)'))
    C = chebfun(ml.ml_anon((lambda t: ml.ml_times(t, ml.exp(ml.ml_mtimes(10j, t)))), '@(t)t.*exp(10i*t)'), ml.ml_horzcat(0, 1))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.sum(ml.ml_get(f, C)), 1.613596461872283)), tol), 18)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.sin(ml.ml_add(x, ml.ml_mtimes(1j, y)))), '@(x,y)sin(x+1i*y)'))
    u = ml.real(f)
    v = ml.imag(f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.diff(u), ml.ml_neg(ml.diff(v, 1, 2)))), tol), 19)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.diff(u, 1, 2), ml.diff(v))), tol), 20)
    d = ml.ml_horzcat(0, 1, 0, 2)
    F = chebfun2v(ml.ml_anon((lambda x, y: ml.sin(ml.ml_times(x, y))), '@(x,y)sin(x.*y)'), ml.ml_anon((lambda x, y: ml.cos(y)), '@(x,y)cos(y)'), d)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.sin(ml.ml_times(x, y))), '@(x,y)sin(x.*y)'), d)
    g = chebfun2(ml.ml_anon((lambda x, y: ml.cos(y)), '@(x,y)cos(y)'), d)
    G = ml.ml_vertcat(f, g)
    plaw = ml.abs(ml.ml_sub(ml.ml_add(ml.ml_mtimes(2, ml.ml_mpower(ml.norm(F), 2)), ml.ml_mtimes(2, ml.ml_mpower(ml.norm(G), 2))), ml.ml_add(ml.ml_mpower(ml.norm(ml.ml_add(F, G)), 2), ml.ml_mpower(ml.norm(ml.ml_sub(F, G)), 2))))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(plaw, tol), 21)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.ml_add(ml.cos(ml.ml_times(ml.ml_mtimes(10, x), ml.ml_power(y, 2))), ml.exp(ml.ml_neg(ml.ml_power(x, 2))))), '@(x,y)cos(10*x.*y.^2)+exp(-x.^2)'))
    F = ml.ml_dispatch('gradient', f)
    C = chebfun(ml.ml_anon((lambda t: ml.ml_times(t, ml.exp(ml.ml_mtimes(10j, t)))), '@(t)t.*exp(10i*t)'), ml.ml_horzcat(0, 1))
    v = ml.integral(F, C)
    ends = ml.ml_sub(ml.ml_get(f, ml.cos(10), ml.sin(10)), ml.ml_get(f, 0, 0))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(v, ends)), tol), 22)
    r1 = 1
    r2 = ml.ml_mrdivide(1, 3)
    d = ml.ml_horzcat(0, ml.ml_mtimes(2, ml.pi), 0, ml.ml_mtimes(2, ml.pi))
    u = chebfun2(ml.ml_anon((lambda u, v: u), '@(u,v)u'), d)
    v = chebfun2(ml.ml_anon((lambda u, v: v), '@(u,v)v'), d)
    F = ml.ml_vertcat(ml.ml_times(ml.ml_neg(ml.ml_add(r1, ml.ml_mtimes(r2, ml.cos(v)))), ml.sin(u)), ml.ml_times(ml.ml_add(r1, ml.ml_mtimes(r2, ml.cos(v))), ml.cos(u)), ml.ml_mtimes(r2, ml.sin(v)))
    G = ml.ml_rdivide(F, 3)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.integral2(ml.dot(G, ml.ml_dispatch('normal', F))), ml.ml_mtimes(ml.ml_mtimes(ml.ml_mtimes(2, ml.ml_mpower(ml.pi, 2)), r1), ml.ml_power(r2, 2)))), tol), 23)
    return pass_
