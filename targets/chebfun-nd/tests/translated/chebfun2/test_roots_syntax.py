"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2/test_roots_syntax.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2 = LazySymbol('chebfun_nd.translated.chebfun2._class', 'chebfun2')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_roots_syntax(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(10, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    f = chebfun2(ml.ml_anon((lambda x, y: ml.cos(ml.ml_add(ml.ml_times(ml.ml_mtimes(7, ml.ml_power(x, 2)), y), y))), '@(x,y)cos(7*x.^2.*y+y)'))
    g = chebfun2(ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(ml.ml_mtimes(7, x), y))), '@(x,y)cos(7*x.*y)'))
    r1 = ml.roots(f, g, 'resultant')
    r2 = ml.roots(f, g, 'ms')
    r3 = ml.roots(f, g, 'marchingsquares')
    r4 = ml.roots(f, g)
    r5 = ml.roots(ml.ml_vertcat(f, g), 'resultant')
    r6 = ml.roots(ml.ml_vertcat(f, g), 'marchingsquares')
    r7 = ml.roots(ml.ml_vertcat(f, g))
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.norm(ml.ml_sub(r1, r5)), 0), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.norm(ml.ml_sub(r2, r3)), 0), 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.norm(ml.ml_sub(r2, r6)), 0), 3)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sort(r4), ml.sort(r6))), tol), 4)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.sort(r4), ml.sort(r5))), tol), 5)
    pass_ = ml.ml_set_cow(pass_, ml.ml_eq(ml.norm(ml.ml_sub(r4, r7)), 0), 6)
    return pass_
