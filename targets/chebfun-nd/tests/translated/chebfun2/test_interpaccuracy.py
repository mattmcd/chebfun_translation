"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_interpaccuracy.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_interpaccuracy(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    f = ml.ml_anon((lambda x, y: ml.exp(ml.ml_mtimes(ml.pi, ml.ml_add(x, y)))), '@(x,y)exp(pi*(x+y))')
    x = 0.995
    y = 0.99
    g = chebfun2(f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(f, x, y), ml.ml_get(g, x, y))), ml.ml_mtimes(3000, tol)), 1)
    x = chebfun2(ml.ml_anon((lambda x, y: x), '@(x,y)x'))
    y = chebfun2(ml.ml_anon((lambda x, y: y), '@(x,y)y'))
    f = ml.exp(ml.ml_mtimes(ml.pi, ml.ml_add(x, y)))
    x = 0.995
    y = 0.99
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(f, x, y), ml.ml_get(g, x, y))), ml.ml_mtimes(1e4, tol)), 2)
    f = ml.ml_anon((lambda x, y: ml.exp(ml.ml_mtimes(ml.ml_neg(100), ml.ml_power(ml.ml_sub(ml.ml_add(ml.ml_sub(ml.ml_power(x, 2), ml.ml_times(x, y)), ml.ml_mtimes(2, ml.ml_power(y, 2))), ml.ml_mrdivide(1, 2)), 2)))), '@(x,y)exp(-100*(x.^2-x.*y+2*y.^2-1/2).^2)')
    g = chebfun2(f)
    twonorm = 0.545563608722019
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.norm(g), twonorm)), ml.ml_mtimes(100, tol)), 3)
    x = 0.995
    y = 0.99
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(f, x, y), ml.ml_get(g, x, y))), ml.ml_mtimes(100, tol)), 4)
    f = chebfun2(ml.ml_anon((lambda x, y: ml.exp(ml.ml_mtimes(3, ml.ml_add(ml.cos(ml.ml_sub(x, 0.1)), ml.cos(ml.ml_sub(y, 0.2)))))), '@(x,y)exp(3*(cos(x-.1)+cos(y-.2)))'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.abs(ml.ml_sub(ml.ml_get(f, 0.1, 0.2), ml.exp(6))), ml.ml_mtimes(1e4, tol)), 5)
    return pass_
