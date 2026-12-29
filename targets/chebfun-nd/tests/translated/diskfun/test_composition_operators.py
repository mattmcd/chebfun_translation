"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfun/test_composition_operators.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
diskfun = LazySymbol('chebfun_nd.translated.diskfun._class', 'diskfun')
diskfunv = LazySymbol('chebfun_nd.translated.diskfunv._class', 'diskfunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_composition_operators(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e3, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    f = diskfun(ml.ml_anon((lambda x, y: ml.ml_add(ml.cos(ml.ml_times(x, y)), ml.sin(ml.ml_times(x, y)))), '@(x,y)cos(x.*y)+sin(x.*(y))'))
    x = diskfun(ml.ml_anon((lambda x, y: x), '@(x,y)x'))
    y = diskfun(ml.ml_anon((lambda x, y: y), '@(x,y)y'))
    exact = ml.ml_anon((lambda x, y: ml.ml_times(ml.ml_add(ml.cos(ml.ml_times(x, y)), ml.sin(ml.ml_times(x, y))), ml.sin(ml.ml_times(ml.ml_sub(x, 0.1), ml.ml_add(y, 0.4))))), '@(x,y)(cos(x.*y)+sin(x.*y)).*sin((x-.1).*(y+.4))')
    g = diskfun((lambda exact=exact: ml.ml_anon((lambda x, y: ml.ml_get(exact, x, y)), '@(x,y)exact(x,y)'))())
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, ml.ml_times(f, ml.sin(ml.ml_times(ml.ml_sub(x, 0.1), ml.ml_add(y, 0.4)))))), tol), 1)
    exact = ml.ml_anon((lambda x, y: ml.cos(ml.ml_add(ml.cos(ml.ml_times(x, y)), ml.sin(ml.ml_times(x, y))))), '@(x,y)cos(cos(x.*y)+sin(x.*y))')
    g = diskfun((lambda exact=exact: ml.ml_anon((lambda x, y: ml.ml_get(exact, x, y)), '@(x,y)exact(x,y)'))())
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, ml.cos(f))), tol), 2)
    exact = ml.ml_anon((lambda x, y: ml.cosh(ml.ml_add(ml.cos(ml.ml_times(x, y)), ml.sin(ml.ml_times(x, y))))), '@(x,y)cosh(cos(x.*y)+sin(x.*y))')
    g = diskfun((lambda exact=exact: ml.ml_anon((lambda x, y: ml.ml_get(exact, x, y)), '@(x,y)exact(x,y)'))())
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, ml.cosh(f))), tol), 3)
    exact = ml.ml_anon((lambda x, y: ml.sin(ml.ml_add(ml.cos(ml.ml_times(x, y)), ml.sin(ml.ml_times(x, y))))), '@(x,y)sin(cos(x.*y)+sin(x.*y))')
    g = diskfun((lambda exact=exact: ml.ml_anon((lambda x, y, z: ml.ml_get(exact, x, y)), '@(x,y,z)exact(x,y)'))())
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, ml.sin(f))), tol), 4)
    exact = ml.ml_anon((lambda x, y: ml.sinh(ml.ml_add(ml.cos(ml.ml_times(x, y)), ml.sin(ml.ml_times(x, y))))), '@(x,y)sinh(cos(x.*y)+sin(x.*y))')
    g = diskfun((lambda exact=exact: ml.ml_anon((lambda x, y: ml.ml_get(exact, x, y)), '@(x,y)exact(x,y)'))())
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, ml.sinh(f))), tol), 5)
    f = diskfun(ml.ml_anon((lambda x, y: ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, x), y))), '@(x,y)sin(pi*x.*y)'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_add(ml.ml_add(f, f), f), ml.ml_mtimes(3, f))), ml.ml_mtimes(100, tol)), 6)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_times(f, f), ml.ml_power(f, 2))), tol), 7)
    f = diskfun(ml.ml_anon((lambda x, y: ml.ml_add(x, y)), '@(x,y)x+y'))
    g = chebfun(ml.ml_anon((lambda t: ml.ml_power(t, 2)), '@(t)t.^2'), ml.ml_horzcat(ml.ml_neg(2), 2))
    h = ml.compose(f, g)
    h_true = diskfun(ml.ml_anon((lambda x, y: ml.ml_power(ml.ml_add(x, y), 2)), '@(x,y)(x+y).^2'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h, h_true)), tol), 8)
    G = chebfun(ml.ml_anon((lambda t: ml.ml_horzcat(ml.ml_power(t, 2), ml.exp(t))), '@(t)[t.^2,exp(t)]'), ml.ml_horzcat(ml.ml_neg(2), 2))
    H = ml.compose(f, G)
    H_true = diskfunv(ml.ml_anon((lambda x, y: ml.ml_power(ml.ml_add(x, y), 2)), '@(x,y)(x+y).^2'), ml.ml_anon((lambda x, y: ml.exp(ml.ml_add(x, y))), '@(x,y)exp(x+y)'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(H, H_true)), tol), 9)
    f = diskfun(ml.ml_anon((lambda x, y: ml.ml_add(x, y)), '@(x,y)x+y'))
    g = chebfun2(ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_power(x, 2), ml.ml_power(y, 2))), '@(x,y)x.^2+y.^2'), ml.ml_horzcat(ml.ml_neg(2), 2, ml.ml_neg(2), 2))
    h = ml.compose(f, g)
    h_true = diskfun(ml.ml_anon((lambda x, y: ml.ml_power(ml.ml_add(x, y), 2)), '@(x,y)(x+y).^2'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h, h_true)), tol), 10)
    H = ml.compose(f, ml.ml_vertcat(g, g))
    H_true = ml.ml_vertcat(h_true, h_true)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(H, H_true)), tol), 11)
    return pass_
