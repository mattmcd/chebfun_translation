"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3v/test_arithmetic.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3v = LazySymbol('chebfun_nd.translated.chebfun3v._class', 'chebfun3v')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_arithmetic(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1e3, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    f = ml.ml_anon((lambda x, y, z: ml.cos(ml.ml_times(ml.ml_times(x, y), z))), '@(x,y,z)cos(x.*y.*z)')
    f = chebfun3v(f, f)
    g = ml.ml_anon((lambda x, y, z: ml.sin(y)), '@(x,y,z)sin(y)')
    g = chebfun3v(g, g)
    plus_exact = ml.ml_anon((lambda x, y, z: ml.ml_add(ml.cos(ml.ml_times(ml.ml_times(x, y), z)), ml.sin(y))), '@(x,y,z)cos(x.*y.*z)+sin(y)')
    plus_exact = chebfun3v(plus_exact, plus_exact)
    minus_exact = ml.ml_anon((lambda x, y, z: ml.ml_sub(ml.cos(ml.ml_times(ml.ml_times(x, y), z)), ml.sin(y))), '@(x,y,z)cos(x.*y.*z)-sin(y)')
    minus_exact = chebfun3v(minus_exact, minus_exact)
    mult_exact = ml.ml_anon((lambda x, y, z: ml.ml_times(ml.cos(ml.ml_times(ml.ml_times(x, y), z)), ml.sin(y))), '@(x,y,z)cos(x.*y.*z).*sin(y)')
    mult_exact = chebfun3v(mult_exact, mult_exact)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_add(f, g), plus_exact)), tol), 1)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_sub(f, g), minus_exact)), tol), 2)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_times(f, g), mult_exact)), tol), 3)
    return pass_
