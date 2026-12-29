"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfun/test_plus.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_plus() -> Any:
    pass_ = ml.ml_empty()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(chebfunpref(), 'cheb2Prefs'), 'chebfun2eps'))
    f1 = ml.ml_anon((lambda x, y: ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, x), y))), '@(x,y)sin(pi*x.*y)')
    f2 = ml.ml_anon((lambda x, y: ml.sin(ml.ml_mtimes(ml.pi, x))), '@(x,y)sin(pi*x)')
    g1 = diskfun(f1)
    g2 = diskfun(f2)
    gplus = ml.ml_add(g1, g2)
    fplus = (lambda f1=f1, f2=f2: ml.ml_anon((lambda t, r: diskfun.pol2cartf((lambda f1=f1, f2=f2: ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_get(f1, x, y), ml.ml_get(f2, x, y))), '@(x,y)f1(x,y)+f2(x,y)'))(), t, r)), '@(t,r)diskfun.pol2cartf(@(x,y)f1(x,y)+f2(x,y),t,r)'))()
    t = ml.ml_mtimes(ml.pi, ml.ml_sub(ml.ml_mtimes(2, ml.rand()), 1))
    r = ml.rand()
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.feval(gplus, t, r, 'polar'), ml.ml_get(fplus, t, r))), tol), 1)
    f1 = ml.ml_anon((lambda x, y: ml.ml_add(ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, x), y)), ml.sin(ml.ml_mtimes(ml.pi, x)))), '@(x,y)sin(pi*x.*y)+sin(pi*x)')
    f2 = ml.ml_anon((lambda x, y: ml.ml_add(ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, ml.ml_sub(x, 0.35)), ml.ml_sub(y, 2.3))), ml.sin(ml.ml_mtimes(ml.pi, ml.ml_sub(x, 0.35))))), '@(x,y)sin(pi*(x-.35).*(y-2.3))+sin(pi*(x-.35))')
    g1 = diskfun(f1)
    g2 = diskfun(f2)
    gplus = ml.ml_add(g1, g2)
    fplus = (lambda f1=f1, f2=f2: ml.ml_anon((lambda t, r: diskfun.pol2cartf((lambda f1=f1, f2=f2: ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_get(f1, x, y), ml.ml_get(f2, x, y))), '@(x,y)f1(x,y)+f2(x,y)'))(), t, r)), '@(t,r)diskfun.pol2cartf(@(x,y)f1(x,y)+f2(x,y),t,r)'))()
    t = ml.ml_mtimes(ml.pi, ml.ml_sub(ml.ml_mtimes(2, ml.rand()), 1))
    r = ml.rand()
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.feval(gplus, t, r, 'polar'), ml.ml_get(fplus, t, r))), tol), 2)
    f = diskfun(ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_power(x, 2), ml.ml_power(y, 2))), '@(x,y)x.^2+y.^2'))
    r = ml.rank(f)
    g = f
    for k in ml.ml_iter(ml.ml_colon(1, 10)):
        g = ml.ml_add(g, f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, ml.ml_mtimes(11, f)), ml.inf), ml.ml_mtimes(ml.ml_dispatch('vscale', g), tol)), 3)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.ml_sub(ml.rank(g), r), 0), 4)
    f = diskfun(ml.ml_anon((lambda x, y: ml.sin(ml.ml_times(x, y))), '@(x,y)sin(x.*y)'))
    g = ml.ml_mtimes(2, f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_sub(g, f), f), ml.inf), tol), 5)
    f = diskfun(ml.ml_anon((lambda x, y: ml.ml_add(x, 1)), '@(x,y)x+1'))
    g = diskfun(ml.ml_anon((lambda x, y: ml.cos(y)), '@(x,y)cos(y)'))
    h = ml.ml_sub(f, g)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.ml_getfield(h, 'nonZeroPoles'), 0), 6)
    f = diskfun(ml.ml_anon((lambda x, y: ml.cos(x)), '@(x,y)cos(x)'))
    g = diskfun(ml.ml_anon((lambda x, y: ml.sin(y)), '@(x,y)sin(y)'))
    h = ml.ml_add(f, g)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.ml_getfield(h, 'nonZeroPoles'), 1), 7)
    h = ml.ml_add(g, f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.ml_getfield(h, 'nonZeroPoles'), 1), 8)
    return pass_
