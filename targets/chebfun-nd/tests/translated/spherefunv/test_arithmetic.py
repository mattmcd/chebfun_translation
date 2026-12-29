"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/spherefunv/test_arithmetic.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')
spherefunv = LazySymbol('chebfun_nd.translated.spherefunv._class', 'spherefunv')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_arithmetic(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e3, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    j = 1
    f = ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x), y), z))), '@(x,y,z)cos(2*pi*x.*y.*z)')
    g = ml.ml_anon((lambda x, y, z: ml.sin(ml.ml_times(ml.ml_times(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x), y), z))), '@(x,y,z)sin(2*pi*x.*y.*z)')
    h = ml.ml_anon((lambda x, y, z: ml.ml_add(1, ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)1+x.*y.*z')
    u = spherefunv(f, g, h)
    v = spherefunv(h, f, g)
    plus_fh = (lambda f=f, h=h: ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_get(f, x, y, z), ml.ml_get(h, x, y, z))), '@(x,y,z)f(x,y,z)+h(x,y,z)'))()
    plus_gf = (lambda f=f, g=g: ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_get(g, x, y, z), ml.ml_get(f, x, y, z))), '@(x,y,z)g(x,y,z)+f(x,y,z)'))()
    plus_hg = (lambda g=g, h=h: ml.ml_anon((lambda x, y, z: ml.ml_add(ml.ml_get(h, x, y, z), ml.ml_get(g, x, y, z))), '@(x,y,z)h(x,y,z)+g(x,y,z)'))()
    plus_exact = spherefunv(plus_fh, plus_gf, plus_hg)
    minus_fh = (lambda f=f, h=h: ml.ml_anon((lambda x, y, z: ml.ml_sub(ml.ml_get(f, x, y, z), ml.ml_get(h, x, y, z))), '@(x,y,z)f(x,y,z)-h(x,y,z)'))()
    minus_gf = (lambda f=f, g=g: ml.ml_anon((lambda x, y, z: ml.ml_sub(ml.ml_get(g, x, y, z), ml.ml_get(f, x, y, z))), '@(x,y,z)g(x,y,z)-f(x,y,z)'))()
    minus_hg = (lambda g=g, h=h: ml.ml_anon((lambda x, y, z: ml.ml_sub(ml.ml_get(h, x, y, z), ml.ml_get(g, x, y, z))), '@(x,y,z)h(x,y,z)-g(x,y,z)'))()
    minus_exact = spherefunv(minus_fh, minus_gf, minus_hg)
    mult_fh = (lambda f=f, h=h: ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_get(f, x, y, z), ml.ml_get(h, x, y, z))), '@(x,y,z)f(x,y,z).*h(x,y,z)'))()
    mult_gf = (lambda f=f, g=g: ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_get(g, x, y, z), ml.ml_get(f, x, y, z))), '@(x,y,z)g(x,y,z).*f(x,y,z)'))()
    mult_hg = (lambda g=g, h=h: ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_get(h, x, y, z), ml.ml_get(g, x, y, z))), '@(x,y,z)h(x,y,z).*g(x,y,z)'))()
    mult_exact = spherefunv(mult_fh, mult_gf, mult_hg)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_add(u, v), plus_exact)), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_sub(u, v), minus_exact)), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_times(u, v), mult_exact)), tol), j)
    return pass_
