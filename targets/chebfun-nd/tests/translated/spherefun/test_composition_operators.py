"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spherefun/test_composition_operators.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
spherefun = LazySymbol('chebfun_nd.translated.spherefun._class', 'spherefun')
spherefunv = LazySymbol('chebfun_nd.translated.spherefunv._class', 'spherefunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_composition_operators(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e3, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_sub(ml.ml_add(ml.ml_add(ml.cos(ml.ml_times(x, y)), ml.sin(ml.ml_times(x, y))), z), 0.1)), '@(x,y,z)cos(x.*y)+sin(x.*y)+z-.1'))
    x = spherefun(ml.ml_anon((lambda x, y, z: x), '@(x,y,z)x'))
    y = spherefun(ml.ml_anon((lambda x, y, z: y), '@(x,y,z)y'))
    z = spherefun(ml.ml_anon((lambda x, y, z: z), '@(x,y,z)z'))
    exact = ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_sub(ml.ml_add(ml.ml_add(ml.cos(ml.ml_times(x, y)), ml.sin(ml.ml_times(x, y))), z), 0.1), ml.sin(ml.ml_times(ml.ml_times(z, ml.ml_sub(x, 0.1)), ml.ml_add(y, 0.4))))), '@(x,y,z)(cos(x.*y)+sin(x.*y)+z-.1).*sin(z.*(x-.1).*(y+.4))')
    g = spherefun((lambda exact=exact: ml.ml_anon((lambda x, y, z: ml.ml_get(exact, x, y, z)), '@(x,y,z)exact(x,y,z)'))())
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, ml.ml_times(f, ml.sin(ml.ml_times(ml.ml_times(z, ml.ml_sub(x, 0.1)), ml.ml_add(y, 0.4)))))), ml.ml_mtimes(100, tol)), 1)
    exact = ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_sub(ml.ml_add(ml.ml_add(ml.cos(ml.ml_times(x, y)), ml.sin(ml.ml_times(x, y))), z), 0.1))), '@(x,y,z)cos(cos(x.*y)+sin(x.*y)+z-.1)')
    g = spherefun((lambda exact=exact: ml.ml_anon((lambda x, y, z: ml.ml_get(exact, x, y, z)), '@(x,y,z)exact(x,y,z)'))())
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, ml.cos(f))), tol), 2)
    exact = ml.ml_anon((lambda x, y, z: ml.cosh(ml.ml_sub(ml.ml_add(ml.ml_add(ml.cos(ml.ml_times(x, y)), ml.sin(ml.ml_times(x, y))), z), 0.1))), '@(x,y,z)cosh(cos(x.*y)+sin(x.*y)+z-.1)')
    g = spherefun((lambda exact=exact: ml.ml_anon((lambda x, y, z: ml.ml_get(exact, x, y, z)), '@(x,y,z)exact(x,y,z)'))())
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, ml.cosh(f))), tol), 3)
    exact = ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_sub(ml.ml_add(ml.ml_add(ml.cos(ml.ml_times(x, y)), ml.sin(ml.ml_times(x, y))), z), 0.1))), '@(x,y,z)sin(cos(x.*y)+sin(x.*y)+z-.1)')
    g = spherefun((lambda exact=exact: ml.ml_anon((lambda x, y, z: ml.ml_get(exact, x, y, z)), '@(x,y,z)exact(x,y,z)'))())
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, ml.sin(f))), tol), 4)
    exact = ml.ml_anon((lambda x, y, z: ml.sinh(ml.ml_sub(ml.ml_add(ml.ml_add(ml.cos(ml.ml_times(x, y)), ml.sin(ml.ml_times(x, y))), z), 0.1))), '@(x,y,z)sinh(cos(x.*y)+sin(x.*y)+z-.1)')
    g = spherefun((lambda exact=exact: ml.ml_anon((lambda x, y, z: ml.ml_get(exact, x, y, z)), '@(x,y,z)exact(x,y,z)'))())
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(g, ml.sinh(f))), tol), 5)
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_add(z, ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, x), y)))), '@(x,y,z)z+sin(pi*x.*y)'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_add(ml.ml_add(f, f), f), ml.ml_mtimes(3, f))), ml.ml_mtimes(100, tol)), 6)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_times(f, f), ml.ml_power(f, 2))), tol), 7)
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_add(z, ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, x), y)))), '@(x,y,z)z+sin(pi*x.*y)'))
    g = chebfun(ml.ml_anon((lambda t: ml.ml_power(t, 2)), '@(t)t.^2'), ml.ml_horzcat(ml.ml_neg(1.5), 1.5))
    h_true = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_power(ml.ml_add(z, ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, x), y))), 2)), '@(x,y,z)(z+sin(pi*x.*y)).^2'))
    h = ml.compose(f, g)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h, h_true)), tol), 8)
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_add(z, ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, x), y)))), '@(x,y,z)z+sin(pi*x.*y)'))
    G = chebfun(ml.ml_anon((lambda t: ml.ml_horzcat(ml.ml_power(t, 2), t, ml.ml_neg(ml.ml_power(t, 2)))), '@(t)[t.^2,t,-t.^2]'), ml.ml_horzcat(ml.ml_neg(1.5), 1.5))
    H_true = spherefunv(ml.ml_anon((lambda x, y, z: ml.ml_power(ml.ml_add(z, ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, x), y))), 2)), '@(x,y,z)(z+sin(pi*x.*y)).^2'), ml.ml_anon((lambda x, y, z: ml.ml_add(z, ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, x), y)))), '@(x,y,z)z+sin(pi*x.*y)'), ml.ml_anon((lambda x, y, z: ml.ml_neg(ml.ml_power(ml.ml_add(z, ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, x), y))), 2))), '@(x,y,z)-(z+sin(pi*x.*y)).^2'))
    H = ml.compose(f, G)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(H, H_true)), tol), 9)
    f = spherefun(ml.ml_anon((lambda x, y, z: ml.ml_add(z, ml.sin(ml.ml_times(ml.ml_mtimes(ml.pi, x), y)))), '@(x,y,z)z+sin(pi*x.*y)'))
    g = chebfun2(ml.ml_anon((lambda x, y: ml.ml_add(x, y)), '@(x,y)x+y'), ml.ml_horzcat(ml.ml_neg(2), 2, ml.ml_neg(2), 2))
    h_true = f
    h = ml.compose(f, g)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h, h_true)), tol), 10)
    G = ml.ml_vertcat(g, g, g)
    H_true = ml.ml_vertcat(f, f, f)
    H = ml.compose(f, G)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(H, H_true)), tol), 11)
    return pass_
