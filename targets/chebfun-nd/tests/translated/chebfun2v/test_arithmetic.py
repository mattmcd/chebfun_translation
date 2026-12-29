"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2v/test_arithmetic.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2v = LazySymbol('chebfun_nd.translated.chebfun2v._class', 'chebfun2v')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_arithmetic(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e3, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    j = 1
    f = ml.ml_anon((lambda x, y: ml.cos(x)), '@(x,y)cos(x)')
    f = chebfun2v(f, f)
    g = ml.ml_anon((lambda x, y: ml.sin(y)), '@(x,y)sin(y)')
    g = chebfun2v(g, g)
    plus_exact = ml.ml_anon((lambda x, y: ml.ml_add(ml.cos(x), ml.sin(y))), '@(x,y)cos(x)+sin(y)')
    plus_exact = chebfun2v(plus_exact, plus_exact)
    minus_exact = ml.ml_anon((lambda x, y: ml.ml_sub(ml.cos(x), ml.sin(y))), '@(x,y)cos(x)-sin(y)')
    minus_exact = chebfun2v(minus_exact, minus_exact)
    mult_exact = ml.ml_anon((lambda x, y: ml.ml_times(ml.cos(x), ml.sin(y))), '@(x,y)cos(x).*sin(y)')
    mult_exact = chebfun2v(mult_exact, mult_exact)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_add(f, g), plus_exact)), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_sub(f, g), minus_exact)), tol), j)
    j = ml.ml_add(j, 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_times(f, g), mult_exact)), tol), j)
    j = ml.ml_add(j, 1)
    return pass_
