"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun3v/test_constructor2.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun3v = LazySymbol('chebfun_nd.translated.chebfun3v._class', 'chebfun3v')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_constructor2(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_lt(_nargin, 1)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(pref, 'cheb3Prefs'), 'chebfun3eps'))
    f1 = ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(x, y), z)), '@(x,y,z)x.*y.*z')
    f2 = ml.ml_anon((lambda x, y, z: ml.ml_mtimes(ml.ml_mtimes(x, y), z)), '@(x,y,z)x*y*z')
    H1 = chebfun3v(f1, f1)
    H2 = chebfun3v(f2, f2, 'vectorize')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(H1, H2)), tol), 1)
    f1 = ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(x, y), z)), '@(x,y,z)x.*y.*z')
    f2 = ml.ml_anon((lambda x, y, z: ml.ml_mtimes(ml.ml_mtimes(x, y), z)), '@(x,y,z)x*y*z')
    dom = ml.ml_horzcat(ml.ml_neg(2), 3, ml.ml_neg(1), 0, ml.ml_neg(1), 1)
    H1 = chebfun3v(f1, f1, dom)
    H2 = chebfun3v(f2, f2, 'vectorize', dom)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(H1, H2)), tol), 2)
    f1 = ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(x, y), z)), '@(x,y,z)x.*y.*z')
    f2 = ml.ml_anon((lambda x, y, z: ml.ml_mtimes(ml.ml_mtimes(x, y), z)), '@(x,y,z)x*y*z')
    H1 = chebfun3v(f1, f1, f1)
    H2 = chebfun3v(f2, f2, f2, 'vectorize')
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(H1, H2)), tol), 3)
    f1 = ml.ml_anon((lambda x, y, z: ml.ml_times(ml.ml_times(x, y), z)), '@(x,y,z)x.*y.*z')
    f2 = ml.ml_anon((lambda x, y, z: ml.ml_mtimes(ml.ml_mtimes(x, y), z)), '@(x,y,z)x*y*z')
    H1 = chebfun3v(f1, f1, f1, dom)
    H2 = chebfun3v(f2, f2, f2, 'vectorize', dom)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(H1, H2)), tol), 4)
    return pass_
