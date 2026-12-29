"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2v/test_isreal.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2v = LazySymbol('chebfun_nd.translated.chebfun2v._class', 'chebfun2v')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_isreal(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(1000, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    f = chebfun2v(ml.ml_anon((lambda x, y: x), '@(x,y)x'), ml.ml_anon((lambda x, y: y), '@(x,y)y'))
    pass_ = ml.ml_set_cow(pass_, ml.isreal(f), 1)
    f = chebfun2v(ml.ml_anon((lambda x, y: x), '@(x,y)x'), ml.ml_anon((lambda x, y: ml.ml_mtimes(1j, y)), '@(x,y)1i*y'))
    pass_ = ml.ml_set_cow(pass_, ml.ml_not(ml.isreal(f)), 2)
    f = ml.real(chebfun2v(ml.ml_anon((lambda x, y: ml.ml_add(ml.ml_mtimes(1j, x), y)), '@(x,y)1i*x+y'), ml.ml_anon((lambda x, y: ml.ml_sub(y, x)), '@(x,y)y-x')))
    pass_ = ml.ml_set_cow(pass_, ml.isreal(f), 3)
    return pass_
