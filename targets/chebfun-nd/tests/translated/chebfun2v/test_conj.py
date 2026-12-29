"""Auto-translated from /Users/mattmcd/Work/Projects/chebfun-translation/vendor/chebfun/tests/chebfun2v/test_conj.m via matlab-backends (NumPy)."""

from __future__ import annotations

from typing import Any

import matlab_runtime_numpy as ml
from chebfun_nd.translated._lazy import LazySymbol
chebfun2v = LazySymbol('chebfun_nd.translated.chebfun2v._class', 'chebfun2v')
chebfunpref = LazySymbol('chebfun_target.prefs', 'chebfunpref')

_UNSET: Any = object()
_PERSIST: dict[str, Any] = {}

def test_conj(pref: Any = _UNSET) -> Any:
    _nargin = len([_a for _a in (pref,) if _a is not _UNSET])
    pass_ = ml.ml_empty()
    if ml.ml_bool(ml.ml_eq(_nargin, 0)):
        pref = chebfunpref()
    tol = ml.ml_mtimes(100, ml.ml_getfield(ml.ml_getfield(pref, 'cheb2Prefs'), 'chebfun2eps'))
    f = chebfun2v(ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(x, y))), '@(x,y)cos(x.*y)'), ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(x, y))), '@(x,y)cos(x.*y)'))
    g = ml.conj(f)
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(f, g)), tol), 1)
    f = chebfun2v(ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(x, y))), '@(x,y)cos(x.*y)'), ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(x, y))), '@(x,y)cos(x.*y)'))
    g = ml.conj(ml.ml_mtimes(1j, f))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_add(ml.ml_mtimes(1j, f), g)), tol), 2)
    f1 = chebfun2v(ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(x, y))), '@(x,y)cos(x.*y)'), ml.ml_anon((lambda x, y: ml.cos(ml.ml_times(x, y))), '@(x,y)cos(x.*y)'))
    f2 = chebfun2v(ml.ml_anon((lambda x, y: ml.sin(ml.ml_add(x, ml.ml_power(y, 2)))), '@(x,y)sin(x+y.^2)'), ml.ml_anon((lambda x, y: ml.sin(ml.ml_add(x, ml.ml_power(y, 2)))), '@(x,y)sin(x+y.^2)'))
    g = ml.conj(ml.ml_add(f1, ml.ml_mtimes(1j, f2)))
    pass_ = ml.ml_set_cow(pass_, ml.ml_lt(ml.norm(ml.ml_sub(ml.ml_sub(f1, ml.ml_mtimes(1j, f2)), g)), tol), 3)
    return pass_
