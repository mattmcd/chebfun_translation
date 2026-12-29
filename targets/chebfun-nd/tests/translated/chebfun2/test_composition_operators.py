"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_composition_operators.m via matlab-backends (NumPy)."""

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

def test_composition_operators(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    j = 1
    f = chebfun2(ml.ml_anon((lambda x, y: ml.ml_sub(ml.ml_add(ml.ml_add(ml.cos(ml.ml_times(x, y)), ml.sin(ml.ml_times(x, y))), y), 0.1)), '@(x,y)cos(x.*y)+sin(x.*y)+y-.1'))
    x = chebfun2(ml.ml_anon((lambda x, y: x), '@(x,y)x'))
    y = chebfun2(ml.ml_anon((lambda x, y: y), '@(x,y)y'))
    exact = ml.ml_anon((lambda x, y: ml.ml_times(ml.ml_sub(ml.ml_add(ml.ml_add(ml.cos(ml.ml_times(x, y)), ml.sin(ml.ml_times(x, y))), y), 0.1), ml.sin(ml.ml_times(ml.ml_sub(x, 0.1), ml.ml_add(y, 0.4))))), '@(x,y)(cos(x.*y)+sin(x.*y)+y-.1).*sin((x-.1).*(y+.4))')
    g = chebfun2((lambda exact=exact: ml.ml_anon((lambda x, y: ml.ml_get(exact, x, y)), '@(x,y)exact(x,y)'))())
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, ml.ml_times(f, ml.sin(ml.ml_times(ml.ml_sub(x, 0.1), ml.ml_add(y, 0.4)))))), tol), 1)
    exact = ml.ml_anon((lambda x, y: ml.cos(ml.ml_sub(ml.ml_add(ml.ml_add(ml.cos(ml.ml_times(x, y)), ml.sin(ml.ml_times(x, y))), y), 0.1))), '@(x,y)cos(cos(x.*y)+sin(x.*y)+y-.1)')
    g = chebfun2((lambda exact=exact: ml.ml_anon((lambda x, y: ml.ml_get(exact, x, y)), '@(x,y)exact(x,y)'))())
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, ml.cos(f))), tol), 2)
    exact = ml.ml_anon((lambda x, y: ml.cosh(ml.ml_sub(ml.ml_add(ml.ml_add(ml.cos(ml.ml_times(x, y)), ml.sin(ml.ml_times(x, y))), y), 0.1))), '@(x,y)cosh(cos(x.*y)+sin(x.*y)+y-.1)')
    g = chebfun2((lambda exact=exact: ml.ml_anon((lambda x, y: ml.ml_get(exact, x, y)), '@(x,y)exact(x,y)'))())
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, ml.cosh(f))), tol), 3)
    exact = ml.ml_anon((lambda x, y: ml.sin(ml.ml_sub(ml.ml_add(ml.ml_add(ml.cos(ml.ml_times(x, y)), ml.sin(ml.ml_times(x, y))), y), 0.1))), '@(x,y)sin(cos(x.*y)+sin(x.*y)+y-.1)')
    g = chebfun2((lambda exact=exact: ml.ml_anon((lambda x, y: ml.ml_get(exact, x, y)), '@(x,y)exact(x,y)'))())
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, ml.sin(f))), tol), 4)
    exact = ml.ml_anon((lambda x, y: ml.sinh(ml.ml_sub(ml.ml_add(ml.ml_add(ml.cos(ml.ml_times(x, y)), ml.sin(ml.ml_times(x, y))), y), 0.1))), '@(x,y)sinh(cos(x.*y)+sin(x.*y)+y-.1)')
    g = chebfun2((lambda exact=exact: ml.ml_anon((lambda x, y: ml.ml_get(exact, x, y)), '@(x,y)exact(x,y)'))())
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, ml.sinh(f))), tol), 5)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.sin(ml.ml_times(ml.ml_mtimes(10, x), y))), '@(x,y)sin(10*x.*y)'), ml.ml_horzcat(ml.ml_neg(1), 2, ml.ml_neg(1), 1))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_add(ml.ml_add(f, f), f), ml.ml_mtimes(3, f))), ml.ml_mtimes(100, tol)), 6)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_times(f, f), ml.ml_power(f, 2))), tol), 7)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.ml_add(x, y)), '@(x,y)x+y'))
    g = chebfun(ml.ml_anon((lambda t: ml.ml_power(t, 2)), '@(t)t.^2'), ml.ml_horzcat(ml.ml_neg(2), 2))
    h = ml.compose(f, g)
    h_true = chebfun2(ml.ml_anon((lambda x, y: ml.ml_power(ml.ml_add(x, y), 2)), '@(x,y)(x+y).^2'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h, h_true)), tol), 8)
    pass_ = ml.ml_set_cow(pass_, ml.ml_not(ml.ml_dispatch('isPeriodicTech', h)), 9)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.ml_add(x, y)), '@(x,y)x+y'))
    G = chebfun(ml.ml_anon((lambda t: ml.ml_horzcat(t, ml.ml_power(t, 2))), '@(t)[t,t.^2]'), ml.ml_horzcat(ml.ml_neg(2), 2))
    H = ml.compose(f, G)
    H_true = chebfun2v(ml.ml_anon((lambda x, y: ml.ml_add(x, y)), '@(x,y)x+y'), ml.ml_anon((lambda x, y: ml.ml_power(ml.ml_add(x, y), 2)), '@(x,y)(x+y).^2'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(H, H_true)), tol), 10)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.ml_times(ml.cos(ml.ml_mtimes(ml.pi, x)), ml.sin(y))), '@(x,y)cos(pi*x).*sin(y)'), ml.ml_horzcat(ml.ml_neg(1), 1, ml.ml_neg(ml.pi), ml.pi), 'trig')
    g = chebfun(ml.ml_anon((lambda t: ml.ml_power(t, 2)), '@(t)t.^2'))
    h = ml.compose(f, g)
    pass_ = ml.ml_set_cow(pass_, ml.ml_dispatch('isPeriodicTech', h), 11)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_getfield(h, 'domain'), ml.ml_getfield(f, 'domain'))), tol), 12)
    g = chebfun(ml.ml_anon((lambda t: ml.ml_horzcat(t, ml.cos(t))), '@(t)[t,cos(t)]'))
    h = ml.compose(f, g)
    pass_ = ml.ml_set_cow(pass_, ml.ml_dispatch('isPeriodicTech', h), 13)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.ml_add(x, ml.ml_mtimes(1j, y))), '@(x,y)x+1i*y'))
    g = chebfun2(ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_power(x, 2), ml.ml_power(y, 2))), '@(x,y)x.^2+y.^2'))
    h_true = chebfun2(ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_power(x, 2), ml.ml_power(y, 2))), '@(x,y)x.^2+y.^2'))
    h = ml.compose(f, g)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h, h_true)), tol), 14)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.exp(ml.ml_mtimes(ml.ml_mtimes(1j, ml.pi), x))), '@(x,y)exp(1i*pi*x)'), 'trig')
    g = chebfun2(ml.ml_anon((lambda x, y: x), '@(x,y)x'))
    h = ml.compose(f, g)
    pass_ = ml.ml_set_cow(pass_, ml.ml_dispatch('isPeriodicTech', h), 15)
    G = chebfun2v(ml.ml_anon((lambda x, y: x), '@(x,y)x'), ml.ml_anon((lambda x, y: y), '@(x,y)y'))
    H = ml.compose(f, G)
    pass_ = ml.ml_set_cow(pass_, ml.ml_dispatch('isPeriodicTech', H), 16)
    return pass_
