"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/diskfunv/test_arithmetic.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
diskfunv = LazySymbol('chebfun_nd.translated.diskfunv._class', 'diskfunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_arithmetic(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e3, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    j = 1
    f = ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x), y))), '@(x,y)cos(2*pi*x.*y)')
    g = ml.ml_anon((lambda x, y: ml.sin(ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x), y))), '@(x,y)sin(2*pi*x.*y)')
    h = ml.ml_anon((lambda x, y: ml.ml_add(1, ml.ml_times(x, y))), '@(x,y)1+x.*y')
    u = diskfunv(f, g)
    v = diskfunv(h, f)
    plus_fh = (lambda f=f, h=h: ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_get(f, x, y), ml.ml_get(h, x, y))), '@(x,y)f(x,y)+h(x,y)'))()
    plus_gf = (lambda f=f, g=g: ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_get(g, x, y), ml.ml_get(f, x, y))), '@(x,y)g(x,y)+f(x,y)'))()
    plus_exact = diskfunv(plus_fh, plus_gf)
    minus_fh = (lambda f=f, h=h: ml.ml_anon((lambda x, y: ml.ml_sub(ml.ml_get(f, x, y), ml.ml_get(h, x, y))), '@(x,y)f(x,y)-h(x,y)'))()
    minus_gf = (lambda f=f, g=g: ml.ml_anon((lambda x, y: ml.ml_sub(ml.ml_get(g, x, y), ml.ml_get(f, x, y))), '@(x,y)g(x,y)-f(x,y)'))()
    minus_exact = diskfunv(minus_fh, minus_gf)
    mult_fh = (lambda f=f, h=h: ml.ml_anon((lambda x, y: ml.ml_times(ml.ml_get(f, x, y), ml.ml_get(h, x, y))), '@(x,y)f(x,y).*h(x,y)'))()
    mult_gf = (lambda f=f, g=g: ml.ml_anon((lambda x, y: ml.ml_times(ml.ml_get(g, x, y), ml.ml_get(f, x, y))), '@(x,y)g(x,y).*f(x,y)'))()
    mult_exact = diskfunv(mult_fh, mult_gf)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_add(u, v), plus_exact)), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_sub(u, v), minus_exact)), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_times(u, v), mult_exact)), tol), j)
    return pass_
