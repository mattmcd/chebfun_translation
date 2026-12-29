"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_trig.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun = LazySymbol('chebfun_target.translated.chebfun._class', 'chebfun')
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_trig(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    C = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    f = ml.ml_cell((ml.cos, ml.sin, ml.tan, ml.cosh, ml.sinh, ml.tanh, ml.tand))
    g = chebfun2(ml.ml_anon((lambda x, y: ml.ml_times(x, ml.ml_power(y, 2))), '@(x,y)x.*y.^2'))
    for jj in ml.ml_iter(ml.ml_colon(1, 7)):
        h = ml.ml_get(ml.ml_cell_get(f, jj), g)
        exact = chebfun2((lambda f=f, jj=jj: ml.ml_anon((lambda x, y: ml.ml_get(ml.ml_cell_get(f, jj), ml.ml_times(x, ml.ml_power(y, 2)))), '@(x,y)f{jj}(x.*y.^2)'))())
        pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(h, exact)), tol), jj)
    u = ml.rand(10, 1)
    v = ml.rand(10, 1)
    u = chebfun(u, 'trig')
    v = chebfun(v, 'trig')
    exact = ml.ml_mtimes(u, ml.ml_transpose(v))
    coeffs = ml.ml_mtimes(ml.ml_dispatch('trigcoeffs', u), ml.ml_transpose(ml.ml_dispatch('trigcoeffs', v)))
    f = chebfun2(coeffs, 'coeffs', 'trig')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, exact)), tol), 8)
    C0 = ml.zeros(3)
    C = C0
    C = ml.ml_set_cow(C, 1, 2, 2)
    f = chebfun2(C, 'trig', 'coeffs')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, 1)), tol), 9)
    x = chebfun2(ml.ml_anon((lambda x, y: x), '@(x,y)x'))
    y = chebfun2(ml.ml_anon((lambda x, y: y), '@(x,y)y'))
    C = C0
    C = ml.ml_set_cow(C, 1, 1, 2)
    f = chebfun2(C, 'trig', 'coeffs')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, ml.exp(ml.ml_mtimes(ml.ml_mtimes(ml.ml_neg(1j), ml.pi), y)))), tol), 10)
    C = C0
    C = ml.ml_set_cow(C, 0.5, 2, 1)
    C = ml.ml_set_cow(C, 0.5, 2, 3)
    f = chebfun2(C, 'trig', 'coeffs')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, ml.cos(ml.ml_mtimes(ml.pi, x)))), tol), 11)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.sin(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x))), '@(x,y)sin(2*pi*x)'), 'trig')
    g = chebfun2(ml.ml_anon((lambda x, y: ml.ml_add(ml.cos(ml.ml_mtimes(ml.ml_mtimes(2, ml.pi), x)), 2)), '@(x,y)cos(2*pi*x)+2'), 'trig')
    pass_ = ml.ml_set_cow(pass_, ml.ml_dispatch('isPeriodicTech', ml.ml_add(f, 1)), 12)
    pass_ = ml.ml_set_cow(pass_, ml.ml_dispatch('isPeriodicTech', ml.ml_power(f, 2)), 13)
    pass_ = ml.ml_set_cow(pass_, ml.ml_dispatch('isPeriodicTech', ml.ml_rdivide(f, g)), 14)
    return pass_
